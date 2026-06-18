# database.py
import sqlite3
from datetime import datetime, timedelta

# подключаюсь к базе (файл создаётся автоматически если не существует)
# check_same_thread=False — чтобы можно было обращаться из разных потоков бота
conn = sqlite3.connect('english_trainer.db', check_same_thread=False)
cursor = conn.cursor()


def init_db():
    # создаю таблицу пользователей, если её ещё нет
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id       INTEGER PRIMARY KEY,
            username      TEXT,
            level         TEXT    DEFAULT 'A1',
            words_learned INTEGER DEFAULT 0,
            correct_streak INTEGER DEFAULT 0,
            total_answered INTEGER DEFAULT 0,
            correct_answers INTEGER DEFAULT 0,
            joined_date   DATE    DEFAULT CURRENT_DATE
        )
    ''')
    # таблица со словами — сюда загружается весь словарный запас
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS words (
            id                  INTEGER PRIMARY KEY AUTOINCREMENT,
            word                TEXT UNIQUE,
            translation         TEXT,
            level               TEXT,
            part_of_speech      TEXT,
            example             TEXT,
            example_translation TEXT
        )
    ''')
    # таблица с предложениями для перевода
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sentences (
            id                  INTEGER PRIMARY KEY AUTOINCREMENT,
            sentence            TEXT UNIQUE,
            translation         TEXT,
            level               TEXT
        )
    ''')
    # прогресс каждого юзера по каждому слову отдельно
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_words (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id       INTEGER,
            word_id       INTEGER,
            correct_count INTEGER DEFAULT 0,
            wrong_count   INTEGER DEFAULT 0,
            last_review   DATE,
            next_review   DATE,
            mastered      BOOLEAN DEFAULT FALSE,
            FOREIGN KEY (user_id) REFERENCES users (user_id),
            FOREIGN KEY (word_id) REFERENCES words (id),
            UNIQUE(user_id, word_id)
        )
    ''')
    # то же самое но для предложений
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_sentences (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id       INTEGER,
            sentence_id   INTEGER,
            correct_count INTEGER DEFAULT 0,
            wrong_count   INTEGER DEFAULT 0,
            last_review   DATE,
            mastered      BOOLEAN DEFAULT FALSE,
            FOREIGN KEY (user_id)     REFERENCES users (user_id),
            FOREIGN KEY (sentence_id) REFERENCES sentences (id),
            UNIQUE(user_id, sentence_id)
        )
    ''')
    conn.commit()


# ── Пользователи ────────────────────────────────────────────────────

def register_user(user_id, username):
    # добавляю юзера, но если уже есть — просто игнорирую (INSERT OR IGNORE)
    cursor.execute(
        "INSERT OR IGNORE INTO users (user_id, username) VALUES (?, ?)",
        (user_id, username)
    )
    conn.commit()


def get_user(user_id):
    # тянуиу всю строку юзера по id
    cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    return cursor.fetchone()


def update_user_stats(user_id, is_correct):
    # всегда увеличиваю счётчик ответов
    cursor.execute(
        "UPDATE users SET total_answered = total_answered + 1 WHERE user_id = ?",
        (user_id,)
    )
    if is_correct:
        # правильно — добавляю к серии и счётчику верных ответов
        cursor.execute(
            "UPDATE users SET correct_answers = correct_answers + 1, "
            "correct_streak = correct_streak + 1 WHERE user_id = ?",
            (user_id,)
        )
    else:
        # ошиблись — серия сбрасывается
        cursor.execute(
            "UPDATE users SET correct_streak = 0 WHERE user_id = ?",
            (user_id,)
        )
    conn.commit()


def update_user_level(user_id, new_level):
    cursor.execute(
        "UPDATE users SET level = ? WHERE user_id = ?",
        (new_level, user_id)
    )
    conn.commit()


def update_user_name(user_id, new_name):
    cursor.execute(
        "UPDATE users SET username = ? WHERE user_id = ?",
        (new_name, user_id)
    )
    conn.commit()


def get_user_stats(user_id):
    # только нужные для статистики поля, не тяну всё подряд
    cursor.execute(
        "SELECT level, words_learned, total_answered, correct_answers, correct_streak "
        "FROM users WHERE user_id = ?",
        (user_id,)
    )
    return cursor.fetchone()


def get_top_users(limit=10):
    # топ по количеству выученных слов, по умолчанию 10 человек
    cursor.execute(
        "SELECT username, words_learned, level FROM users ORDER BY words_learned DESC LIMIT ?",
        (limit,)
    )
    return cursor.fetchall()


def get_user_level(user_id):
    cursor.execute("SELECT level FROM users WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()
    # если юзер вдруг не найден — возвращаю дефолтный уровень A1
    return result[0] if result else "A1"


# ── Слова ────────────────────────────────────────────────────────────

def add_word_to_db(word_data):
    # INSERT OR IGNORE — если слово уже есть, просто пропускаю, не падаю
    cursor.execute('''
        INSERT OR IGNORE INTO words (word, translation, level, part_of_speech, example, example_translation)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        word_data["word"], word_data["translation"], word_data["level"],
        word_data["part"], word_data["example"], word_data["example_translation"]
    ))
    conn.commit()


def get_unlearned_words(user_id, level, limit=10):
    # беру слова нужного уровня, которые юзер ещё не выучил (mastered != TRUE)
    # ORDER BY RANDOM() — каждый раз разный набор
    cursor.execute('''
        SELECT w.id, w.word, w.translation, w.example, w.example_translation
        FROM words w
        WHERE w.level = ?
        AND w.id NOT IN (
            SELECT word_id FROM user_words WHERE user_id = ? AND mastered = TRUE
        )
        ORDER BY RANDOM()
        LIMIT ?
    ''', (level, user_id, limit))
    return cursor.fetchall()


def save_word_result(user_id, word_id, is_correct):
    """Сохраняет результат по слову. Возвращает True если слово стало выученным."""
    today = datetime.now().date()
    # правильно ответил — следующий показ через 3 дня, ошибся — через 1
    next_review = today + timedelta(days=3 if is_correct else 1)

    # если запись уже есть — обновляю счётчики, иначе создаю новую
    cursor.execute('''
        INSERT INTO user_words (user_id, word_id, correct_count, wrong_count, last_review, next_review)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(user_id, word_id) DO UPDATE SET
            correct_count = correct_count + ?,
            wrong_count   = wrong_count + ?,
            last_review   = ?,
            next_review   = ?
    ''', (
        user_id, word_id,
        1 if is_correct else 0,
        0 if is_correct else 1,
        today, next_review,
        1 if is_correct else 0,
        0 if is_correct else 1,
        today, next_review,
    ))
    conn.commit()

    # проверяю: если ответил правильно 5 раз и ещё не засчитано — считаю выученным
    cursor.execute(
        "SELECT correct_count, mastered FROM user_words WHERE user_id = ? AND word_id = ?",
        (user_id, word_id)
    )
    row = cursor.fetchone()
    if row and row[0] >= 5 and not row[1]:
        cursor.execute(
            "UPDATE user_words SET mastered = TRUE WHERE user_id = ? AND word_id = ?",
            (user_id, word_id)
        )
        # увеличиваю счётчик выученных слов у юзера
        cursor.execute(
            "UPDATE users SET words_learned = words_learned + 1 WHERE user_id = ?",
            (user_id,)
        )
        conn.commit()
        return True  # слово выучено — сообщаю об этом наверх
    return False


# ── Предложения ──────────────────────────────────────────────────────

def add_sentence_to_db(sentence_data):
    cursor.execute('''
        INSERT OR IGNORE INTO sentences (sentence, translation, level)
        VALUES (?, ?, ?)
    ''', (sentence_data["sentence"], sentence_data["translation"], sentence_data["level"]))
    conn.commit()


def get_unlearned_sentences(user_id, level, limit=5):
    # аналогично словам — беру невыученные предложения нужного уровня
    cursor.execute('''
        SELECT s.id, s.sentence, s.translation
        FROM sentences s
        WHERE s.level = ?
        AND s.id NOT IN (
            SELECT sentence_id FROM user_sentences WHERE user_id = ? AND mastered = TRUE
        )
        ORDER BY RANDOM()
        LIMIT ?
    ''', (level, user_id, limit))
    return cursor.fetchall()


def save_sentence_result(user_id, sentence_id, is_correct):
    """Сохраняет результат по предложению. Возвращает True если стало выученным."""
    today = datetime.now().date()

    cursor.execute('''
        INSERT INTO user_sentences (user_id, sentence_id, correct_count, wrong_count, last_review)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(user_id, sentence_id) DO UPDATE SET
            correct_count = correct_count + ?,
            wrong_count   = wrong_count + ?,
            last_review   = ?
    ''', (
        user_id, sentence_id,
        1 if is_correct else 0,
        0 if is_correct else 1,
        today,
        1 if is_correct else 0,
        0 if is_correct else 1,
        today,
    ))
    conn.commit()

    # для предложений порог ниже — хватает 3 правильных ответа
    cursor.execute(
        "SELECT correct_count, mastered FROM user_sentences WHERE user_id = ? AND sentence_id = ?",
        (user_id, sentence_id)
    )
    row = cursor.fetchone()
    if row and row[0] >= 3 and not row[1]:
        cursor.execute(
            "UPDATE user_sentences SET mastered = TRUE WHERE user_id = ? AND sentence_id = ?",
            (user_id, sentence_id)
        )
        cursor.execute(
            "UPDATE users SET words_learned = words_learned + 1 WHERE user_id = ?",
            (user_id,)
        )
        conn.commit()
        return True
    return False


# ── Уровень ──────────────────────────────────────────────────────────

def grant_all_level_words(user_id, level):
    """
    Вызываю после успешного теста — засчитываю всё что юзер ещё не выучил вручную.
    Создаю записи сразу как mastered=TRUE, чтобы не гонять через тренировки.
    words_learned увеличиваю только на реально новые единицы.
    """
    today = datetime.now().date()

    # беру все слова уровня и смотрю какие уже выучены
    cursor.execute("SELECT id FROM words WHERE level = ?", (level,))
    all_word_ids = [r[0] for r in cursor.fetchall()]

    cursor.execute(
        "SELECT word_id FROM user_words WHERE user_id = ? AND mastered = TRUE",
        (user_id,)
    )
    mastered_word_ids = {r[0] for r in cursor.fetchall()}

    new_mastered = 0
    for wid in all_word_ids:
        if wid in mastered_word_ids:
            continue  # уже выучено — пропускаю
        cursor.execute('''
            INSERT INTO user_words (user_id, word_id, correct_count, wrong_count, last_review, next_review, mastered)
            VALUES (?, ?, 5, 0, ?, ?, TRUE)
            ON CONFLICT(user_id, word_id) DO UPDATE SET mastered = TRUE
        ''', (user_id, wid, today, today))
        new_mastered += 1

    # то же самое для предложений
    cursor.execute("SELECT id FROM sentences WHERE level = ?", (level,))
    all_sent_ids = [r[0] for r in cursor.fetchall()]

    cursor.execute(
        "SELECT sentence_id FROM user_sentences WHERE user_id = ? AND mastered = TRUE",
        (user_id,)
    )
    mastered_sent_ids = {r[0] for r in cursor.fetchall()}

    for sid in all_sent_ids:
        if sid in mastered_sent_ids:
            continue
        cursor.execute('''
            INSERT INTO user_sentences (user_id, sentence_id, correct_count, wrong_count, last_review, mastered)
            VALUES (?, ?, 3, 0, ?, TRUE)
            ON CONFLICT(user_id, sentence_id) DO UPDATE SET mastered = TRUE
        ''', (user_id, sid, today))
        new_mastered += 1

    # одним запросом обновляю итоговый счётчик
    if new_mastered > 0:
        cursor.execute(
            "UPDATE users SET words_learned = words_learned + ? WHERE user_id = ?",
            (new_mastered, user_id)
        )
    conn.commit()
    return new_mastered


def check_level_up(user_id, current_level):
    from config import LEVEL_THRESHOLDS, LEVELS_ORDER
    cursor.execute("SELECT words_learned FROM users WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    if not row:
        return None
    words_learned = row[0]

    # нахожу текущий уровень в порядке уровней
    idx = LEVELS_ORDER.index(current_level) if current_level in LEVELS_ORDER else -1
    if idx < 0 or idx + 1 >= len(LEVELS_ORDER):
        return None  # уровень не найден или уже максимальный

    # если набрал достаточно — повышаю уровень
    if words_learned >= LEVEL_THRESHOLDS.get(current_level, 9999):
        next_level = LEVELS_ORDER[idx + 1]
        update_user_level(user_id, next_level)
        return next_level
    return None


def get_total_items_up_to_level(current_level):
    from config import LEVELS_ORDER
    if current_level not in LEVELS_ORDER:
        return 0
    
    # собираю все уровни от A1 до текущего включительно
    idx = LEVELS_ORDER.index(current_level)
    levels_to_include = LEVELS_ORDER[:idx + 1]
    
    # динамически строю IN (?, ?, ...) под нужное количество уровней
    placeholders = ','.join('?' for _ in levels_to_include)
    
    # считаю слова и предложения суммарно — это максимум прогресса для прогресс-бара
    cursor.execute(f"SELECT COUNT(*) FROM words WHERE level IN ({placeholders})", levels_to_include)
    words_count = cursor.fetchone()[0]
    
    cursor.execute(f"SELECT COUNT(*) FROM sentences WHERE level IN ({placeholders})", levels_to_include)
    sentences_count = cursor.fetchone()[0]
    
    return words_count + sentences_count

init_db()