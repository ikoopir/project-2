# handlers.py
import random
import re
from difflib import SequenceMatcher

from aiogram import types, F
from aiogram.filters import Command

from config import LEVELS, LEVELS_ORDER, progress_bar
from keyboards import get_main_keyboard
from database import (
    get_user, register_user, get_user_stats, get_user_level,
    update_user_stats, update_user_level, update_user_name,
    save_word_result, save_sentence_result,
    get_unlearned_words, get_unlearned_sentences,
    get_top_users, grant_all_level_words, get_total_items_up_to_level
)
from words_base import init_words_to_db

# ─── Глобальные состояния ──────────────────────────────────────────
# словарь активных сессий: user_id → данные текущей тренировки/теста
learn_sessions = {}
# что бот сейчас ждёт от юзера: "answer", "name_new", "confirm_interrupt" и т.д.
waiting_input = {}
# кэш имён — чтобы каждый раз не лезть в базу за именем
user_names_cache = {}
# если юзер хочет прервать сессию — запоминаю куда он хочет перейти
pending_interrupt = {}


def get_name(user_id: int) -> str:
    # сначала смотрю в кэш, в базу иду только если не нашёл
    if user_id in user_names_cache:
        return user_names_cache[user_id]
    user = get_user(user_id)
    if user and user[1]:
        user_names_cache[user_id] = user[1]
        return user[1]
    return "Друг"  # на случай если имя не задано


def check_spelling(user_answer: str, correct: str) -> dict:
    # убираю знаки препинания, лишние пробелы и привожу к нижнему регистру
    def clean(text: str) -> str:
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        return re.sub(r'\s+', ' ', text).strip()

    u = clean(user_answer)
    # поддержка нескольких вариантов ответа через "/" (например "big/large")
    variants = [clean(v) for v in correct.split("/")]
    
    if u in variants:
        return {"correct": True, "feedback": "✅ Верно!"}
        
    main_correct = variants[0]
    # SequenceMatcher считает похожесть двух строк от 0 до 1
    sim = SequenceMatcher(None, u, main_correct).ratio()
    
    # градация: почти точно / близко / совсем мимо
    if sim >= 0.85:
        return {"correct": False, "feedback": f"⚠️ Почти! → `{correct}`"}
    if sim >= 0.65:
        return {"correct": False, "feedback": f"⚠️ Близко! → `{correct}`"}
        
    return {"correct": False, "feedback": f"❌ Правильно: `{correct}`"}


async def show_message(bot, chat_id: int, user_id: int, text: str, markup=None):
    # обёртка над send_message чтобы везде не повторять parse_mode
    sent = await bot.send_message(chat_id, text, parse_mode="Markdown", reply_markup=markup)
    return sent


def build_session_items(words, sentences):
    # собираю слова и предложения в единый список с типом ("word"/"sentence")
    # потом перемешиваю — чтобы всё шло вперемешку, а не блоками
    items = []
    for row in words:
        items.append(("word", row[0], row[1], row[2], row[3]))
    for row in sentences:
        items.append(("sentence", row[0], row[1], row[2], None))
    random.shuffle(items)
    return items


def session_header(session: dict) -> str:
    # шапка над каждым вопросом — прогресс-бар + счёт
    # для теста дополнительно показываю нужное количество правильных
    items = session["items"]
    index = session["index"]
    total = len(items)
    correct = session["correct"]
    is_test = session["type"] == "test"
    bar = progress_bar(index, total)
    
    if is_test:
        target = session["target_level"]
        need = session["need"]
        return (
            f"🎯 *Тест → {target}*\n"
            f"{bar} {index}/{total}\n"
            f"✅ {correct}/{need} \n"
            f"╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌\n"
        )
    else:
        return (
            f"📚 *Тренировка*\n"
            f"{bar} {index}/{total}\n"
            f"✅ {correct}/{index if index else 0}\n"
            f"╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌\n"
        )


def question_text(session: dict) -> str:
    # формирую текст вопроса в зависимости от типа (слово или предложение)
    index = session["index"]
    kind, db_id, show_text, answer_text, hint = session["items"][index]
    header = session_header(session)
    if kind == "word":
        return f"{header}📖 *{show_text}*\n\n✍️ Напиши перевод:"
    else:
        return f"{header}💬 *Переведи:*\n\n_{show_text}_"


def result_text(session: dict, feedback: str, is_correct: bool, points: int) -> str:
    # текст после ответа — берём items[index - 1] потому что index уже сдвинут
    index = session["index"] - 1
    kind, db_id, show_text, answer_text, hint = session["items"][index]
    header = session_header(session)
    
    emoji = "✅" if is_correct else "❌"
    if kind == "word":
        card = f"{emoji} *{show_text}*"
    else:
        card = f"{emoji} _{show_text}_"
    
    score_line = f"➕ +{points}" if is_correct else f"➖ -{points}"
    return f"{header}{card}\n\n{feedback}\n\n{score_line}"


def finish_text(session: dict) -> str:
    # итоговый экран: считаю процент, рисую звёзды (1-5) и формирую текст
    correct = session["correct"]
    total = len(session["items"])
    pct = int(correct / total * 100) if total else 0
    stars = "⭐" * min(5, max(1, pct // 20))
    is_test = session["type"] == "test"

    if is_test:
        target = session["target_level"]
        need = session["need"]
        if correct >= need:
            return (
                f"🎉 *УРОВЕНЬ ПОВЫШЕН!*\n\n"
                f"{stars}\n"
                f"✅ {correct}/{total} ({pct}%)\n"
                f"📚 Новый уровень: *{target}*\n\n"
                f"Все слова и предложения уровня засчитаны! 🏆"
            )
        else:
            return (
                f"😔 *Тест не пройден*\n\n"
                f"{stars}\n"
                f"✅ {correct}/{total} ({pct}%)\n"
                f"🎯 Нужно: {need}/{total}\n\n"
                f"💪 Продолжай учить и попробуй снова!"
            )
    else:
        return (
            f"🏁 *Тренировка завершена!*\n\n"
            f"{stars}\n"
            f"✅ {correct}/{total} ({pct}%)\n\n"
            f"Нажми 📚 *Учить* для продолжения!"
        )


async def ask_interrupt(message: types.Message, target_action: str):
    # если юзер нажал кнопку пока идёт сессия — спрашиваю подтверждение
    # запоминаю куда он хотел перейти, чтобы потом туда и направить
    user_id = message.from_user.id
    pending_interrupt[user_id] = target_action
    waiting_input[user_id] = "confirm_interrupt"
    await show_message(
        message.bot, message.chat.id, user_id,
        f"⚠️ *Идёт выполнение задания!*\n\n"
        f"Вы точно хотите прервать его и перейти в *{target_action}*?\n"
        f"_(Прогресс текущего теста/тренировки не сохранится, нужно будет начать с нуля)_\n\n"
        f"Напиши `да` (прервать) или `нет` (продолжить задание).",
        get_main_keyboard()
    )


async def register_handlers(dp):

    @dp.message(Command("start"))
    async def cmd_start(message: types.Message):
        user_id = message.from_user.id

        user = get_user(user_id)
        if user:
            # уже зарегистрирован — показываю приветствие с текущим прогрессом
            name = get_name(user_id)
            stats = get_user_stats(user_id)
            level = stats[0] if stats else "A1"
            learned = stats[1] if stats else 0
            text = (
                f"👋 С возвращением, *{name}*!\n\n"
                f"📚 Уровень: *{level}*\n"
                f"📖 Выучено: *{learned}*\n\n"
                f"Выбери действие 👇"
            )
            await show_message(message.bot, message.chat.id, user_id, text, get_main_keyboard())
        else:
            # новый юзер — прошу ввести имя, жду ответа в режиме "name_new"
            text = (
                "🌟 *Добро пожаловать!*\n\n"
                "Как тебя зовут?\n"
                "Напиши своё имя:"
            )
            await show_message(message.bot, message.chat.id, user_id, text)
            waiting_input[user_id] = "name_new"

    @dp.message(F.text == "📚 Учить")
    async def btn_learn(message: types.Message):
        user_id = message.from_user.id
        # если сессия уже идёт — не запускаю новую, а спрашиваю про прерывание
        if user_id in learn_sessions:
            await ask_interrupt(message, "📚 Учить")
            return
        await _begin_learning(message.bot, message.chat.id, user_id)

    @dp.message(F.text == "🎯 Тест")
    async def btn_test(message: types.Message):
        user_id = message.from_user.id
        if user_id in learn_sessions:
            await ask_interrupt(message, "🎯 Тест")
            return
        await _begin_test(message.bot, message.chat.id, user_id)

    @dp.message(F.text == "📊 Статистика")
    async def btn_stats(message: types.Message):
        user_id = message.from_user.id
        if user_id in learn_sessions:
            await ask_interrupt(message, "📊 Статистика")
            return
        await _show_stats(message.bot, message.chat.id, user_id)

    @dp.message(F.text == "🏆 Рейтинг")
    async def btn_top(message: types.Message):
        user_id = message.from_user.id
        if user_id in learn_sessions:
            await ask_interrupt(message, "🏆 Рейтинг")
            return
        await _show_top(message.bot, message.chat.id, user_id)

    # ─── Текстовый роутер — всё что не кнопка попадает сюда ──────────
    @dp.message(F.text)
    async def text_router(message: types.Message):
        user_id = message.from_user.id
        text_in = message.text.strip()
        mode = waiting_input.get(user_id)  # что сейчас ждём от этого юзера

        # ─── ПОДТВЕРЖДЕНИЕ ПРЕРЫВАНИЯ СЕССИИ ───
        if mode == "confirm_interrupt":
            if text_in.lower() == "да":
                # стираю текущую сессию и запускаю то что он просил
                learn_sessions.pop(user_id, None)
                waiting_input.pop(user_id, None)
                action = pending_interrupt.pop(user_id, None)
                
                if action == "📚 Учить":
                    await _begin_learning(message.bot, message.chat.id, user_id)
                elif action == "🎯 Тест":
                    await _begin_test(message.bot, message.chat.id, user_id)
                elif action == "📊 Статистика":
                    await _show_stats(message.bot, message.chat.id, user_id)
                elif action == "🏆 Рейтинг":
                    await _show_top(message.bot, message.chat.id, user_id)
                return
            else:
                # юзер передумал — убираю pending и возвращаю к текущему вопросу
                pending_interrupt.pop(user_id, None)
                session = learn_sessions.get(user_id)
                if session:
                    waiting_input[user_id] = "answer"
                    await show_message(
                        message.bot, message.chat.id, user_id, 
                        "▶️ *Продолжаем задание:*\n\n" + question_text(session),
                        get_main_keyboard()
                    )
                else:
                    waiting_input.pop(user_id, None)
                    await show_message(message.bot, message.chat.id, user_id, "Выбери действие 👇", get_main_keyboard())
                return

        # ─── РЕГИСТРАЦИЯ И СМЕНА ИМЕНИ ───
        if mode == "name_new":
            if not text_in or len(text_in) > 30:
                await show_message(message.bot, message.chat.id, user_id, "⚠️ Имя должно быть 1-30 символов. Попробуй ещё раз:")
                return
            user_names_cache[user_id] = text_in
            register_user(user_id, text_in)
            init_words_to_db()  # загружаю слова в базу при первой регистрации
            waiting_input.pop(user_id, None)
            await show_message(
                message.bot, message.chat.id, user_id,
                f"✨ *Приятно познакомиться, {text_in}!*\n\n"
                f"Уровень: *A1 — Начальный*\n"
                f"Нажми 📚 *Учить* — и поехали! 🚀",
                get_main_keyboard()
            )
            return

        # смена имени через "имя: НовоеИмя"
        if text_in.lower().startswith("имя:"):
            new_name = text_in.split(":", 1)[1].strip()
            if not new_name or len(new_name) > 30:
                await show_message(message.bot, message.chat.id, user_id, "⚠️ Имя должно быть от 1 до 30 символов. Попробуй ещё раз:", get_main_keyboard())
                return
            user_names_cache[user_id] = new_name
            update_user_name(user_id, new_name)
            await show_message(message.bot, message.chat.id, user_id, f"✅ Имя успешно изменено на *{new_name}*!", get_main_keyboard())
            return

        # ─── ОТВЕТ НА КАРТОЧКУ (ТЕСТ ИЛИ ТРЕНИРОВКА) ───
        if mode == "answer":
            session = learn_sessions.get(user_id)
            if not session:
                # сессия пропала (бот перезапустился?) — сбрасываю состояние
                waiting_input.pop(user_id, None)
                await show_message(message.bot, message.chat.id, user_id, "Сессия сброшена. Нажми 📚 *Учить*.", get_main_keyboard())
                return

            index = session["index"]
            items = session["items"]
            if index >= len(items):
                await _finish_session(message.bot, message.chat.id, user_id, session)
                return

            kind, db_id, show_text, answer_text, hint = items[index]
            result = check_spelling(text_in, answer_text)
            is_correct = result["correct"]

            if is_correct:
                session["correct"] += 1

            # в тренировке прогресс сохраняется, в тесте — нет
            if session["type"] == "learn":
                update_user_stats(user_id, is_correct)
                if kind == "word":
                    save_word_result(user_id, db_id, is_correct)
                else:
                    save_sentence_result(user_id, db_id, is_correct)

            # сдвигаю индекс ПОСЛЕ сохранения чтобы result_text взял правильный элемент
            session["index"] += 1
            feedback = result["feedback"]
            waiting_input[user_id] = None

            user_stats = get_user_stats(user_id)
            points = 10 if is_correct else 0

            # 1️⃣ результат текущего ответа
            rt = result_text(session, feedback, is_correct, points)
            await show_message(message.bot, message.chat.id, user_id, rt)

            # 2️⃣ если вопросы кончились — финишируем, иначе показываем следующий
            if session["index"] >= len(items):
                await _finish_session(message.bot, message.chat.id, user_id, session)
            else:
                waiting_input[user_id] = "answer"
                await show_message(message.bot, message.chat.id, user_id, question_text(session))
            return

        # юзер написал что-то непонятное вне любого режима
        await show_message(message.bot, message.chat.id, user_id, "Выбери действие 👇", get_main_keyboard())

    # ─── Внутренние функции ──────────────────────────────────────────

    async def _begin_learning(bot, chat_id: int, user_id: int):
        user = get_user(user_id)
        if not user:
            await show_message(bot, chat_id, user_id, "Напиши /start для начала.")
            return

        level = user[2] or "A1"
        n_words = LEVELS[level]["words_per_session"]
        # предложений беру примерно вдвое меньше чем слов, минимум 2
        n_sents = max(2, n_words // 2)

        words = get_unlearned_words(user_id, level, n_words)
        sents = get_unlearned_sentences(user_id, level, n_sents)

        if not words and not sents:
            # всё выучено — предлагаю идти на тест
            await show_message(
                bot, chat_id, user_id,
                f"🎉 *Все слова уровня {level} выучены!*\n\nНажми *🎯 Тест*, чтобы повыситься!",
                get_main_keyboard()
            )
            return

        items = build_session_items(words, sents)
        session = {
            "items": items,
            "index": 0,
            "type": "learn",
            "correct": 0,
        }
        learn_sessions[user_id] = session
        waiting_input[user_id] = "answer"

        await show_message(bot, chat_id, user_id, question_text(session))

    async def _begin_test(bot, chat_id: int, user_id: int):
        user = get_user(user_id)
        if not user:
            await show_message(bot, chat_id, user_id, "Напиши /start для начала.")
            return

        current_level = user[2] or "A1"
        if current_level == "C1":
            # максимальный уровень — тест не нужен
            await show_message(
                bot, chat_id, user_id,
                "🏆 *Ты уже на максимальном уровне C1!*\n\nТы настоящий профи! 👏",
                get_main_keyboard()
            )
            return

        n_test = LEVELS[current_level]["test_words"]
        words = get_unlearned_words(user_id, current_level, n_test)
        n_sents = max(3, n_test // 3)
        sents = get_unlearned_sentences(user_id, current_level, n_sents)

        total_items = len(words) + len(sents)
        if total_items < n_test:
            # слов не хватает — значит юзер ещё не доучил уровень
            await show_message(
                bot, chat_id, user_id,
                f"📚 *Не хватает слов для теста!*\n\n"
                f"Найдено: {total_items} из {n_test} нужных\n"
                f"Продолжай учить уровень *{current_level}*.",
                get_main_keyboard()
            )
            return

        idx = LEVELS_ORDER.index(current_level)
        next_level = LEVELS_ORDER[idx + 1]
        items = build_session_items(words, sents)
        # нужно 90% правильных ответов чтобы пройти тест
        need = int(len(items) * 0.9)

        session = {
            "items": items,
            "index": 0,
            "type": "test",
            "correct": 0,
            "need": need,
            "target_level": next_level,
            "passed_level": current_level,
        }
        learn_sessions[user_id] = session
        waiting_input[user_id] = "answer"

        await show_message(bot, chat_id, user_id, question_text(session))

    async def _finish_session(bot, chat_id: int, user_id: int, session: dict):
        is_test = session["type"] == "test"
        correct = session["correct"]
        total = len(session["items"])

        if is_test:
            target = session["target_level"]
            passed_level = session.get("passed_level", "A1")
            need = session["need"]
            if correct >= need:
                # тест пройден — повышаю уровень и засчитываю все слова уровня
                update_user_level(user_id, target)
                grant_all_level_words(user_id, passed_level)

        ft = finish_text(session)
        stats = get_user_stats(user_id)
        if stats:
            ft += f"\n\n📖 Всего выучено: *{stats[1]}*"

        # чищу сессию — юзер снова в главном меню
        learn_sessions.pop(user_id, None)
        waiting_input.pop(user_id, None)

        await show_message(bot, chat_id, user_id, ft, get_main_keyboard())

    async def _show_stats(bot, chat_id: int, user_id: int):
        stats = get_user_stats(user_id)
        if not stats:
            await show_message(bot, chat_id, user_id, "Начни обучение — нажми 📚 *Учить*!", get_main_keyboard())
            return

        level, learned, total, correct, streak = stats
        name = get_name(user_id)
        lvl_name = LEVELS[level]["name"]

        from config import LEVELS_ORDER
        
        # считаю сколько всего элементов доступно до текущего уровня включительно
        total_items_available = get_total_items_up_to_level(level)
        # защита от деления на ноль если база вдруг пуста
        if total_items_available == 0:
            total_items_available = 1 
            
        bar = progress_bar(learned, total_items_available)
        streak_str = f"🔥 x{streak} правильных ответов"

        text = (
            f"📊 *Профиль — {name}*\n\n"
            f"🎓 Уровень: *{level}* — {lvl_name}\n"
            f"📖 Выучено: *{learned}* слов\n"
            f"{streak_str}\n\n"
            f"📈 Прогресс изучения ({level}):\n"
            f"{bar} {learned}/{total_items_available}\n\n"
            f"✏️ Чтобы сменить имя, напиши:\n`имя: НовоеИмя`"
        )
        await show_message(bot, chat_id, user_id, text, get_main_keyboard())
        waiting_input[user_id] = "stats"

    async def _show_top(bot, chat_id: int, user_id: int):
        top = get_top_users(10)
        if not top:
            await show_message(bot, chat_id, user_id, "Пока никого нет в топе! Будь первым! 🚀", get_main_keyboard())
            return
        medals = ["🥇", "🥈", "🥉"]
        lines = ["🏆 *Топ игроков* (по выученным словам)\n"]
        for i, (username, learned, level) in enumerate(top, 1):
            # первые 3 — медали, остальные — просто номер
            m = medals[i - 1] if i <= 3 else f"`{i}.`"
            lines.append(f"{m} *{username}* — {learned} слов · {level}")
        await show_message(bot, chat_id, user_id, "\n".join(lines), get_main_keyboard())