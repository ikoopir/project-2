# words_base.py — База слов и предложений (A1–C1)

# ─────────────────────────────────────────────
# УРОВЕНЬ A1 — Самые базовые слова и фразы
# ─────────────────────────────────────────────
A1_WORDS = [
    {"word": "hello", "translation": "привет", "part": "interjection", "example": "Hello! How are you?", "example_translation": "Привет! Как дела?"},
    {"word": "goodbye", "translation": "до свидания", "part": "interjection", "example": "Goodbye, see you tomorrow!", "example_translation": "До свидания, увидимся завтра!"},
    {"word": "please", "translation": "пожалуйста", "part": "interjection", "example": "Please help me.", "example_translation": "Пожалуйста, помоги мне."},
    {"word": "thank you", "translation": "спасибо", "part": "phrase", "example": "Thank you for your help.", "example_translation": "Спасибо за твою помощь."},
    {"word": "sorry", "translation": "извини", "part": "interjection", "example": "Sorry, I am late.", "example_translation": "Извини, я опоздал."},
    {"word": "excuse me", "translation": "простите", "part": "phrase", "example": "Excuse me, where is the station?", "example_translation": "Простите, где станция?"},
    {"word": "good morning", "translation": "доброе утро", "part": "phrase", "example": "Good morning! Did you sleep well?", "example_translation": "Доброе утро! Ты хорошо поспал?"},
    {"word": "good night", "translation": "спокойной ночи", "part": "phrase", "example": "Good night, sweet dreams.", "example_translation": "Спокойной ночи, сладких снов."},
    {"word": "I", "translation": "я", "part": "pronoun", "example": "I am a student.", "example_translation": "Я студент."},
    {"word": "you", "translation": "ты / вы", "part": "pronoun", "example": "You are my best friend.", "example_translation": "Ты мой лучший друг."},
    {"word": "he", "translation": "он", "part": "pronoun", "example": "He is a doctor.", "example_translation": "Он врач."},
    {"word": "she", "translation": "она", "part": "pronoun", "example": "She loves cats.", "example_translation": "Она любит кошек."},
    {"word": "we", "translation": "мы", "part": "pronoun", "example": "We are a team.", "example_translation": "Мы команда."},
    {"word": "they", "translation": "они", "part": "pronoun", "example": "They live in Moscow.", "example_translation": "Они живут в Москве."},
    {"word": "be", "translation": "быть", "part": "verb", "example": "I want to be happy.", "example_translation": "Я хочу быть счастливым."},
    {"word": "have", "translation": "иметь", "part": "verb", "example": "I have a dog.", "example_translation": "У меня есть собака."},
    {"word": "go", "translation": "идти", "part": "verb", "example": "Let's go to school.", "example_translation": "Давай пойдём в школу."},
    {"word": "see", "translation": "видеть", "part": "verb", "example": "I see the sun.", "example_translation": "Я вижу солнце."},
    {"word": "know", "translation": "знать", "part": "verb", "example": "I know the answer.", "example_translation": "Я знаю ответ."},
    {"word": "think", "translation": "думать", "part": "verb", "example": "I think it is right.", "example_translation": "Я думаю, что это правильно."},
    {"word": "want", "translation": "хотеть", "part": "verb", "example": "I want a cup of tea.", "example_translation": "Я хочу чашку чая."},
    {"word": "like", "translation": "нравиться", "part": "verb", "example": "I like pizza.", "example_translation": "Мне нравится пицца."},
    {"word": "love", "translation": "любить", "part": "verb", "example": "I love my family.", "example_translation": "Я люблю свою семью."},
    {"word": "help", "translation": "помогать", "part": "verb", "example": "Can you help me, please?", "example_translation": "Можешь мне помочь, пожалуйста?"},
    {"word": "eat", "translation": "есть / кушать", "part": "verb", "example": "I eat breakfast at seven.", "example_translation": "Я завтракаю в семь."},
    {"word": "drink", "translation": "пить", "part": "verb", "example": "She drinks coffee every morning.", "example_translation": "Она пьёт кофе каждое утро."},
    {"word": "sleep", "translation": "спать", "part": "verb", "example": "I sleep eight hours a night.", "example_translation": "Я сплю восемь часов ночью."},
    {"word": "read", "translation": "читать", "part": "verb", "example": "I read a book every evening.", "example_translation": "Я читаю книгу каждый вечер."},
    {"word": "write", "translation": "писать", "part": "verb", "example": "Please write your name here.", "example_translation": "Пожалуйста, напиши своё имя здесь."},
    {"word": "speak", "translation": "говорить", "part": "verb", "example": "I speak a little English.", "example_translation": "Я немного говорю по-английски."},
    {"word": "come", "translation": "приходить", "part": "verb", "example": "Come and sit with me.", "example_translation": "Приходи и садись со мной."},
    {"word": "work", "translation": "работать", "part": "verb", "example": "My father works in a bank.", "example_translation": "Мой отец работает в банке."},
    {"word": "open", "translation": "открывать", "part": "verb", "example": "Open your book to page ten.", "example_translation": "Открой книгу на странице десять."},
    {"word": "close", "translation": "закрывать", "part": "verb", "example": "Please close the window.", "example_translation": "Пожалуйста, закрой окно."},
    {"word": "buy", "translation": "покупать", "part": "verb", "example": "I want to buy some milk.", "example_translation": "Я хочу купить молока."},
    {"word": "give", "translation": "давать", "part": "verb", "example": "Give me the pen, please.", "example_translation": "Дай мне ручку, пожалуйста."},
    {"word": "take", "translation": "брать", "part": "verb", "example": "Take this umbrella with you.", "example_translation": "Возьми этот зонт с собой."},
    {"word": "make", "translation": "делать / готовить", "part": "verb", "example": "I make dinner at six.", "example_translation": "Я готовлю ужин в шесть."},
    {"word": "listen", "translation": "слушать", "part": "verb", "example": "Listen to me carefully.", "example_translation": "Слушай меня внимательно."},
    {"word": "watch", "translation": "смотреть", "part": "verb", "example": "We watch films on Friday.", "example_translation": "Мы смотрим фильмы в пятницу."},
    {"word": "house", "translation": "дом", "part": "noun", "example": "This is my house.", "example_translation": "Это мой дом."},
    {"word": "family", "translation": "семья", "part": "noun", "example": "My family is small.", "example_translation": "Моя семья небольшая."},
    {"word": "friend", "translation": "друг", "part": "noun", "example": "She is my best friend.", "example_translation": "Она моя лучшая подруга."},
    {"word": "school", "translation": "школа", "part": "noun", "example": "I go to school every day.", "example_translation": "Я хожу в школу каждый день."},
    {"word": "book", "translation": "книга", "part": "noun", "example": "This book is very interesting.", "example_translation": "Эта книга очень интересная."},
    {"word": "water", "translation": "вода", "part": "noun", "example": "I drink a lot of water.", "example_translation": "Я пью много воды."},
    {"word": "food", "translation": "еда", "part": "noun", "example": "The food here is great.", "example_translation": "Еда здесь отличная."},
    {"word": "time", "translation": "время", "part": "noun", "example": "What time is it?", "example_translation": "Который сейчас час?"},
    {"word": "day", "translation": "день", "part": "noun", "example": "Have a nice day!", "example_translation": "Хорошего дня!"},
    {"word": "year", "translation": "год", "part": "noun", "example": "Happy New Year!", "example_translation": "С Новым Годом!"},
    {"word": "city", "translation": "город", "part": "noun", "example": "Moscow is a big city.", "example_translation": "Москва — большой город."},
    {"word": "car", "translation": "машина", "part": "noun", "example": "My dad has a red car.", "example_translation": "У папы красная машина."},
    {"word": "phone", "translation": "телефон", "part": "noun", "example": "My phone is out of battery.", "example_translation": "У моего телефона нет зарядки."},
    {"word": "money", "translation": "деньги", "part": "noun", "example": "I don't have much money.", "example_translation": "У меня не много денег."},
    {"word": "name", "translation": "имя", "part": "noun", "example": "What is your name?", "example_translation": "Как тебя зовут?"},
    {"word": "big", "translation": "большой", "part": "adjective", "example": "This is a very big dog.", "example_translation": "Это очень большая собака."},
    {"word": "small", "translation": "маленький", "part": "adjective", "example": "I have a small room.", "example_translation": "У меня маленькая комната."},
    {"word": "good", "translation": "хороший", "part": "adjective", "example": "It is a good idea.", "example_translation": "Это хорошая идея."},
    {"word": "bad", "translation": "плохой", "part": "adjective", "example": "This is a bad situation.", "example_translation": "Это плохая ситуация."},
    {"word": "happy", "translation": "счастливый", "part": "adjective", "example": "I am very happy today.", "example_translation": "Я очень счастлив сегодня."},
    {"word": "new", "translation": "новый", "part": "adjective", "example": "I got a new phone.", "example_translation": "Я купил новый телефон."},
    {"word": "old", "translation": "старый", "part": "adjective", "example": "This is an old building.", "example_translation": "Это старое здание."},
    {"word": "hot", "translation": "горячий", "part": "adjective", "example": "The tea is very hot.", "example_translation": "Чай очень горячий."},
    {"word": "cold", "translation": "холодный", "part": "adjective", "example": "It is cold outside today.", "example_translation": "Сегодня на улице холодно."},
    {"word": "today", "translation": "сегодня", "part": "adverb", "example": "What day is it today?", "example_translation": "Какой сегодня день?"},
    {"word": "tomorrow", "translation": "завтра", "part": "adverb", "example": "See you tomorrow morning.", "example_translation": "Увидимся завтра утром."},
    {"word": "now", "translation": "сейчас", "part": "adverb", "example": "I am busy right now.", "example_translation": "Я сейчас занят."},
    {"word": "always", "translation": "всегда", "part": "adverb", "example": "I always brush my teeth.", "example_translation": "Я всегда чищу зубы."},
    {"word": "never", "translation": "никогда", "part": "adverb", "example": "I never eat meat.", "example_translation": "Я никогда не ем мясо."},
    {"word": "sometimes", "translation": "иногда", "part": "adverb", "example": "I sometimes watch TV.", "example_translation": "Я иногда смотрю телевизор."},
    {"word": "How are you?", "translation": "Как дела?", "part": "phrase", "example": "Hi! How are you? — I am fine!", "example_translation": "Привет! Как дела? — Всё хорошо!"},
    {"word": "I don't know", "translation": "Я не знаю", "part": "phrase", "example": "I don't know the answer.", "example_translation": "Я не знаю ответ."},
    {"word": "No problem", "translation": "Нет проблем", "part": "phrase", "example": "Can you help? — No problem!", "example_translation": "Поможешь? — Нет проблем!"},
    {"word": "How old are you?", "translation": "Сколько тебе лет?", "part": "phrase", "example": "How old are you? — I am twenty.", "example_translation": "Сколько тебе лет? — Мне двадцать."},
    {"word": "Where are you from?", "translation": "Откуда ты?", "part": "phrase", "example": "Where are you from? — I am from Russia.", "example_translation": "Откуда ты? — Я из России."},
]

# ─────────────────────────────────────────────
# УРОВЕНЬ A2
# ─────────────────────────────────────────────
A2_WORDS = [
    {"word": "understand", "translation": "понимать", "part": "verb", "example": "I don't understand this word.", "example_translation": "Я не понимаю это слово."},
    {"word": "remember", "translation": "помнить", "part": "verb", "example": "I remember that day well.", "example_translation": "Я хорошо помню тот день."},
    {"word": "forget", "translation": "забывать", "part": "verb", "example": "Don't forget to call me!", "example_translation": "Не забудь мне позвонить!"},
    {"word": "believe", "translation": "верить", "part": "verb", "example": "I believe in you.", "example_translation": "Я верю в тебя."},
    {"word": "hope", "translation": "надеяться", "part": "verb", "example": "I hope the weather is good.", "example_translation": "Я надеюсь, что погода будет хорошей."},
    {"word": "wait", "translation": "ждать", "part": "verb", "example": "Please wait for me outside.", "example_translation": "Пожалуйста, подожди меня снаружи."},
    {"word": "ask", "translation": "спрашивать", "part": "verb", "example": "You can ask me anything.", "example_translation": "Ты можешь спросить меня о чём угодно."},
    {"word": "answer", "translation": "отвечать", "part": "verb", "example": "Please answer my question.", "example_translation": "Пожалуйста, ответь на мой вопрос."},
    {"word": "call", "translation": "звонить", "part": "verb", "example": "Call me when you arrive.", "example_translation": "Позвони мне, когда приедешь."},
    {"word": "send", "translation": "отправлять", "part": "verb", "example": "Send me the file, please.", "example_translation": "Отправь мне файл, пожалуйста."},
    {"word": "change", "translation": "менять", "part": "verb", "example": "You can change your mind.", "example_translation": "Ты можешь изменить своё мнение."},
    {"word": "decide", "translation": "решать", "part": "verb", "example": "I decided to study abroad.", "example_translation": "Я решил учиться за рубежом."},
    {"word": "explain", "translation": "объяснять", "part": "verb", "example": "Can you explain this to me?", "example_translation": "Ты можешь объяснить мне это?"},
    {"word": "find", "translation": "находить", "part": "verb", "example": "I can't find my keys.", "example_translation": "Я не могу найти ключи."},
    {"word": "keep", "translation": "хранить / продолжать", "part": "verb", "example": "Keep up the good work!", "example_translation": "Продолжай в том же духе!"},
    {"word": "meet", "translation": "встречать", "part": "verb", "example": "I met her at the party.", "example_translation": "Я познакомился с ней на вечеринке."},
    {"word": "move", "translation": "двигаться / переезжать", "part": "verb", "example": "We are moving to a new city.", "example_translation": "Мы переезжаем в новый город."},
    {"word": "need", "translation": "нуждаться", "part": "verb", "example": "I need your help right now.", "example_translation": "Мне сейчас нужна твоя помощь."},
    {"word": "plan", "translation": "планировать", "part": "verb", "example": "We are planning a trip.", "example_translation": "Мы планируем поездку."},
    {"word": "start", "translation": "начинать", "part": "verb", "example": "The lesson starts at nine.", "example_translation": "Урок начинается в девять."},
    {"word": "stop", "translation": "останавливаться", "part": "verb", "example": "Please stop talking!", "example_translation": "Пожалуйста, прекрати говорить!"},
    {"word": "travel", "translation": "путешествовать", "part": "verb", "example": "I love to travel in summer.", "example_translation": "Я люблю путешествовать летом."},
    {"word": "try", "translation": "пробовать", "part": "verb", "example": "Try this new dish!", "example_translation": "Попробуй это новое блюдо!"},
    {"word": "use", "translation": "использовать", "part": "verb", "example": "Use a dictionary if you need.", "example_translation": "Используй словарь, если нужно."},
    {"word": "visit", "translation": "посещать", "part": "verb", "example": "I want to visit Paris.", "example_translation": "Я хочу посетить Париж."},
    {"word": "weather", "translation": "погода", "part": "noun", "example": "The weather today is great.", "example_translation": "Сегодня отличная погода."},
    {"word": "trip", "translation": "поездка", "part": "noun", "example": "We had a great trip.", "example_translation": "У нас была отличная поездка."},
    {"word": "job", "translation": "работа / профессия", "part": "noun", "example": "She has a good job.", "example_translation": "У неё хорошая работа."},
    {"word": "health", "translation": "здоровье", "part": "noun", "example": "Health is very important.", "example_translation": "Здоровье очень важно."},
    {"word": "problem", "translation": "проблема", "part": "noun", "example": "We have a big problem.", "example_translation": "У нас большая проблема."},
    {"word": "question", "translation": "вопрос", "part": "noun", "example": "I have a question for you.", "example_translation": "У меня есть вопрос к тебе."},
    {"word": "information", "translation": "информация", "part": "noun", "example": "I need more information.", "example_translation": "Мне нужно больше информации."},
    {"word": "important", "translation": "важный", "part": "adjective", "example": "This is very important.", "example_translation": "Это очень важно."},
    {"word": "different", "translation": "разный / другой", "part": "adjective", "example": "We have different opinions.", "example_translation": "У нас разные мнения."},
    {"word": "easy", "translation": "лёгкий", "part": "adjective", "example": "This task is easy.", "example_translation": "Это задание лёгкое."},
    {"word": "difficult", "translation": "сложный", "part": "adjective", "example": "English grammar can be difficult.", "example_translation": "Английская грамматика может быть сложной."},
    {"word": "interesting", "translation": "интересный", "part": "adjective", "example": "That is a very interesting idea.", "example_translation": "Это очень интересная идея."},
    {"word": "often", "translation": "часто", "part": "adverb", "example": "I often go to the gym.", "example_translation": "Я часто хожу в зал."},
    {"word": "already", "translation": "уже", "part": "adverb", "example": "I have already eaten.", "example_translation": "Я уже поел."},
    {"word": "still", "translation": "всё ещё", "part": "adverb", "example": "She is still sleeping.", "example_translation": "Она всё ещё спит."},
]

# ─────────────────────────────────────────────
# УРОВЕНЬ B1
# ─────────────────────────────────────────────
B1_WORDS = [
    {"word": "achieve", "translation": "достигать", "part": "verb", "example": "He achieved his goals.", "example_translation": "Он достиг своих целей."},
    {"word": "consider", "translation": "рассматривать", "part": "verb", "example": "Consider all the options.", "example_translation": "Рассмотри все варианты."},
    {"word": "develop", "translation": "развивать", "part": "verb", "example": "She developed a new skill.", "example_translation": "Она развила новый навык."},
    {"word": "improve", "translation": "улучшать", "part": "verb", "example": "I want to improve my English.", "example_translation": "Я хочу улучшить свой английский."},
    {"word": "increase", "translation": "увеличивать", "part": "verb", "example": "Prices have increased this year.", "example_translation": "Цены выросли в этом году."},
    {"word": "reduce", "translation": "сокращать", "part": "verb", "example": "We need to reduce waste.", "example_translation": "Нам нужно сократить отходы."},
    {"word": "require", "translation": "требовать", "part": "verb", "example": "This job requires experience.", "example_translation": "Эта работа требует опыта."},
    {"word": "suggest", "translation": "предлагать", "part": "verb", "example": "I suggest we meet tomorrow.", "example_translation": "Я предлагаю встретиться завтра."},
    {"word": "support", "translation": "поддерживать", "part": "verb", "example": "I support your decision.", "example_translation": "Я поддерживаю твоё решение."},
    {"word": "involve", "translation": "включать / вовлекать", "part": "verb", "example": "The project involves many people.", "example_translation": "Проект включает много людей."},
    {"word": "benefit", "translation": "польза / выгода", "part": "noun", "example": "What are the benefits of exercise?", "example_translation": "Какова польза от упражнений?"},
    {"word": "challenge", "translation": "вызов / трудность", "part": "noun", "example": "Learning English is a challenge.", "example_translation": "Изучение английского — это вызов."},
    {"word": "environment", "translation": "окружающая среда", "part": "noun", "example": "We must protect the environment.", "example_translation": "Мы должны защищать окружающую среду."},
    {"word": "experience", "translation": "опыт", "part": "noun", "example": "She has a lot of experience.", "example_translation": "У неё большой опыт."},
    {"word": "opportunity", "translation": "возможность", "part": "noun", "example": "This is a great opportunity.", "example_translation": "Это отличная возможность."},
    {"word": "opinion", "translation": "мнение", "part": "noun", "example": "In my opinion, this is wrong.", "example_translation": "По моему мнению, это неправильно."},
    {"word": "result", "translation": "результат", "part": "noun", "example": "The result was unexpected.", "example_translation": "Результат оказался неожиданным."},
    {"word": "society", "translation": "общество", "part": "noun", "example": "Society is changing fast.", "example_translation": "Общество меняется быстро."},
    {"word": "technology", "translation": "технология", "part": "noun", "example": "Technology makes life easier.", "example_translation": "Технологии делают жизнь легче."},
    {"word": "situation", "translation": "ситуация", "part": "noun", "example": "The situation is serious.", "example_translation": "Ситуация серьёзная."},
    {"word": "aware", "translation": "осознающий", "part": "adjective", "example": "Are you aware of the risks?", "example_translation": "Ты осознаёшь риски?"},
    {"word": "effective", "translation": "эффективный", "part": "adjective", "example": "This is an effective method.", "example_translation": "Это эффективный метод."},
    {"word": "significant", "translation": "значительный", "part": "adjective", "example": "There is a significant difference.", "example_translation": "Есть значительная разница."},
    {"word": "likely", "translation": "вероятный", "part": "adjective", "example": "It is likely to rain tomorrow.", "example_translation": "Завтра, вероятно, будет дождь."},
    {"word": "however", "translation": "однако", "part": "adverb", "example": "I like fish. However, I hate shrimp.", "example_translation": "Я люблю рыбу. Однако я ненавижу креветки."},
    {"word": "therefore", "translation": "поэтому", "part": "adverb", "example": "I was tired, therefore I slept.", "example_translation": "Я устал, поэтому уснул."},
    {"word": "despite", "translation": "несмотря на", "part": "preposition", "example": "Despite the rain, we walked.", "example_translation": "Несмотря на дождь, мы шли."},
    {"word": "although", "translation": "хотя", "part": "conjunction", "example": "Although it was late, she worked.", "example_translation": "Хотя было поздно, она работала."},
]

# ─────────────────────────────────────────────
# УРОВЕНЬ B2
# ─────────────────────────────────────────────
B2_WORDS = [
    {"word": "acquire", "translation": "приобретать", "part": "verb", "example": "She acquired new skills quickly.", "example_translation": "Она быстро приобрела новые навыки."},
    {"word": "adapt", "translation": "адаптироваться", "part": "verb", "example": "You need to adapt to change.", "example_translation": "Тебе нужно адаптироваться к переменам."},
    {"word": "advocate", "translation": "выступать за", "part": "verb", "example": "She advocates for equal rights.", "example_translation": "Она выступает за равные права."},
    {"word": "assess", "translation": "оценивать", "part": "verb", "example": "We need to assess the situation.", "example_translation": "Нам нужно оценить ситуацию."},
    {"word": "collaborate", "translation": "сотрудничать", "part": "verb", "example": "We collaborated on the project.", "example_translation": "Мы сотрудничали над проектом."},
    {"word": "contribute", "translation": "вносить вклад", "part": "verb", "example": "Everyone should contribute.", "example_translation": "Каждый должен вносить вклад."},
    {"word": "determine", "translation": "определять", "part": "verb", "example": "Success is determined by effort.", "example_translation": "Успех определяется усилиями."},
    {"word": "establish", "translation": "устанавливать", "part": "verb", "example": "They established a new company.", "example_translation": "Они основали новую компанию."},
    {"word": "facilitate", "translation": "облегчать / содействовать", "part": "verb", "example": "Technology facilitates learning.", "example_translation": "Технологии облегчают обучение."},
    {"word": "implement", "translation": "внедрять", "part": "verb", "example": "We will implement the plan.", "example_translation": "Мы внедрим план."},
    {"word": "maintain", "translation": "поддерживать / утверждать", "part": "verb", "example": "Maintain a healthy lifestyle.", "example_translation": "Поддерживай здоровый образ жизни."},
    {"word": "negotiate", "translation": "вести переговоры", "part": "verb", "example": "They negotiated a better deal.", "example_translation": "Они договорились о лучших условиях."},
    {"word": "pursue", "translation": "преследовать / стремиться", "part": "verb", "example": "Pursue your dreams with passion.", "example_translation": "Стремись к своим мечтам со страстью."},
    {"word": "approach", "translation": "подход", "part": "noun", "example": "We need a new approach.", "example_translation": "Нам нужен новый подход."},
    {"word": "consequence", "translation": "последствие", "part": "noun", "example": "Think about the consequences.", "example_translation": "Подумай о последствиях."},
    {"word": "evidence", "translation": "доказательство", "part": "noun", "example": "There is no evidence of that.", "example_translation": "Нет никаких доказательств этого."},
    {"word": "impact", "translation": "влияние", "part": "noun", "example": "The impact was enormous.", "example_translation": "Влияние было огромным."},
    {"word": "perspective", "translation": "точка зрения", "part": "noun", "example": "Look at it from my perspective.", "example_translation": "Посмотри на это с моей точки зрения."},
    {"word": "phenomenon", "translation": "явление", "part": "noun", "example": "This is a natural phenomenon.", "example_translation": "Это природное явление."},
    {"word": "ambiguous", "translation": "неоднозначный", "part": "adjective", "example": "His statement was ambiguous.", "example_translation": "Его заявление было неоднозначным."},
    {"word": "comprehensive", "translation": "всесторонний", "part": "adjective", "example": "This is a comprehensive guide.", "example_translation": "Это всестороннее руководство."},
    {"word": "controversial", "translation": "спорный", "part": "adjective", "example": "It's a controversial topic.", "example_translation": "Это спорная тема."},
    {"word": "crucial", "translation": "решающий", "part": "adjective", "example": "This step is crucial.", "example_translation": "Этот шаг решающий."},
    {"word": "inevitable", "translation": "неизбежный", "part": "adjective", "example": "Change is inevitable.", "example_translation": "Перемены неизбежны."},
    {"word": "Having said that", "translation": "Тем не менее", "part": "phrase", "example": "Having said that, there are risks.", "example_translation": "Тем не менее, есть риски."},
    {"word": "It goes without saying", "translation": "Само собой разумеется", "part": "phrase", "example": "It goes without saying that honesty matters.", "example_translation": "Само собой разумеется, что честность важна."},
    {"word": "To a certain extent", "translation": "В определённой мере", "part": "phrase", "example": "To a certain extent, you are right.", "example_translation": "В определённой мере ты прав."},
]

# ─────────────────────────────────────────────
# УРОВЕНЬ C1
# ─────────────────────────────────────────────
C1_WORDS = [
    {"word": "alleviate", "translation": "облегчать / смягчать", "part": "verb", "example": "This medicine alleviates pain.", "example_translation": "Это лекарство облегчает боль."},
    {"word": "articulate", "translation": "чётко выражать", "part": "verb", "example": "She articulated her ideas clearly.", "example_translation": "Она чётко изложила свои идеи."},
    {"word": "corroborate", "translation": "подтверждать", "part": "verb", "example": "Evidence corroborates his story.", "example_translation": "Доказательства подтверждают его историю."},
    {"word": "discern", "translation": "различать / распознавать", "part": "verb", "example": "It's hard to discern the truth.", "example_translation": "Трудно распознать правду."},
    {"word": "disseminate", "translation": "распространять", "part": "verb", "example": "They disseminate information quickly.", "example_translation": "Они быстро распространяют информацию."},
    {"word": "elucidate", "translation": "разъяснять", "part": "verb", "example": "Please elucidate your argument.", "example_translation": "Пожалуйста, разъясните свой аргумент."},
    {"word": "exacerbate", "translation": "усугублять", "part": "verb", "example": "Stress exacerbates the problem.", "example_translation": "Стресс усугубляет проблему."},
    {"word": "foster", "translation": "воспитывать / поощрять", "part": "verb", "example": "Schools should foster creativity.", "example_translation": "Школы должны поощрять творчество."},
    {"word": "infer", "translation": "делать вывод", "part": "verb", "example": "What can we infer from this?", "example_translation": "Какой вывод мы можем сделать из этого?"},
    {"word": "mitigate", "translation": "смягчать", "part": "verb", "example": "Measures to mitigate climate change.", "example_translation": "Меры по смягчению изменения климата."},
    {"word": "perpetuate", "translation": "увековечивать", "part": "verb", "example": "This perpetuates the stereotype.", "example_translation": "Это увековечивает стереотип."},
    {"word": "reconcile", "translation": "примирять / согласовывать", "part": "verb", "example": "They reconciled their differences.", "example_translation": "Они урегулировали разногласия."},
    {"word": "abstraction", "translation": "абстракция", "part": "noun", "example": "His theory is pure abstraction.", "example_translation": "Его теория — чистая абстракция."},
    {"word": "discourse", "translation": "дискурс / рассуждение", "part": "noun", "example": "Political discourse has changed.", "example_translation": "Политический дискурс изменился."},
    {"word": "paradigm", "translation": "парадигма", "part": "noun", "example": "This shifts the whole paradigm.", "example_translation": "Это меняет всю парадигму."},
    {"word": "rhetoric", "translation": "риторика", "part": "noun", "example": "His speech was full of rhetoric.", "example_translation": "Его речь была полна риторики."},
    {"word": "scrutiny", "translation": "пристальное изучение", "part": "noun", "example": "Under public scrutiny, she resigned.", "example_translation": "Под пристальным вниманием общества она подала в отставку."},
    {"word": "clandestine", "translation": "тайный", "part": "adjective", "example": "A clandestine meeting took place.", "example_translation": "Состоялась тайная встреча."},
    {"word": "ephemeral", "translation": "мимолётный", "part": "adjective", "example": "Fame can be ephemeral.", "example_translation": "Слава может быть мимолётной."},
    {"word": "intrinsic", "translation": "внутренний / присущий", "part": "adjective", "example": "It has intrinsic value.", "example_translation": "Это имеет внутреннюю ценность."},
    {"word": "paradoxical", "translation": "парадоксальный", "part": "adjective", "example": "It's paradoxical but true.", "example_translation": "Это парадоксально, но верно."},
    {"word": "pervasive", "translation": "повсеместный", "part": "adjective", "example": "Social media is pervasive.", "example_translation": "Социальные сети повсеместны."},
    {"word": "ubiquitous", "translation": "вездесущий", "part": "adjective", "example": "Smartphones are ubiquitous now.", "example_translation": "Смартфоны теперь вездесущи."},
    {"word": "The fact of the matter is", "translation": "Дело в том, что", "part": "phrase", "example": "The fact of the matter is, we failed.", "example_translation": "Дело в том, что мы потерпели неудачу."},
    {"word": "Needless to say", "translation": "Излишне говорить", "part": "phrase", "example": "Needless to say, he was upset.", "example_translation": "Излишне говорить, что он был расстроен."},
    {"word": "All things considered", "translation": "Если взвесить всё", "part": "phrase", "example": "All things considered, it went well.", "example_translation": "Если взвесить всё, это прошло хорошо."},
    {"word": "By and large", "translation": "В целом / в общем", "part": "phrase", "example": "By and large, the plan worked.", "example_translation": "В целом план сработал."},
]

# ─────────────────────────────────────────────
# ПРЕДЛОЖЕНИЯ — A1
# ─────────────────────────────────────────────
A1_SENTENCES = [
    {"sentence": "I am a student.", "translation": "Я студент."},
    {"sentence": "She has a cat.", "translation": "У неё есть кошка."},
    {"sentence": "We go to school every day.", "translation": "Мы ходим в школу каждый день."},
    {"sentence": "He likes pizza.", "translation": "Ему нравится пицца."},
    {"sentence": "I drink water in the morning.", "translation": "Я пью воду по утрам."},
    {"sentence": "My name is Anna.", "translation": "Меня зовут Анна."},
    {"sentence": "They live in a big city.", "translation": "Они живут в большом городе."},
    {"sentence": "I love my family.", "translation": "Я люблю свою семью."},
    {"sentence": "Please open the door.", "translation": "Пожалуйста, открой дверь."},
    {"sentence": "What time is it?", "translation": "Который сейчас час?"},
    {"sentence": "I am very happy today.", "translation": "Я очень счастлив сегодня."},
    {"sentence": "Can you help me?", "translation": "Можешь мне помочь?"},
    {"sentence": "I eat breakfast at seven.", "translation": "Я завтракаю в семь."},
    {"sentence": "She reads books every evening.", "translation": "Она читает книги каждый вечер."},
    {"sentence": "This is my new phone.", "translation": "Это мой новый телефон."},
]

# ─────────────────────────────────────────────
# ПРЕДЛОЖЕНИЯ — A2
# ─────────────────────────────────────────────
A2_SENTENCES = [
    {"sentence": "I don't understand this word.", "translation": "Я не понимаю это слово."},
    {"sentence": "She decided to study abroad.", "translation": "Она решила учиться за рубежом."},
    {"sentence": "Can you explain this to me?", "translation": "Ты можешь объяснить мне это?"},
    {"sentence": "I need more information about the trip.", "translation": "Мне нужно больше информации о поездке."},
    {"sentence": "Don't forget to call me tonight.", "translation": "Не забудь позвонить мне сегодня вечером."},
    {"sentence": "The weather today is very different from yesterday.", "translation": "Сегодняшняя погода очень отличается от вчерашней."},
    {"sentence": "I often go to the gym after work.", "translation": "Я часто хожу в зал после работы."},
    {"sentence": "We are planning a trip to Spain.", "translation": "Мы планируем поездку в Испанию."},
    {"sentence": "She has already finished her homework.", "translation": "Она уже сделала домашнее задание."},
    {"sentence": "I hope the weather will be good tomorrow.", "translation": "Я надеюсь, что завтра будет хорошая погода."},
    {"sentence": "He still can't find his keys.", "translation": "Он всё ещё не может найти ключи."},
    {"sentence": "Please wait for me outside the café.", "translation": "Пожалуйста, подожди меня у кафе."},
    {"sentence": "Health is the most important thing in life.", "translation": "Здоровье — самое важное в жизни."},
    {"sentence": "I find learning languages very interesting.", "translation": "Я нахожу изучение языков очень интересным."},
    {"sentence": "They are moving to a new apartment next month.", "translation": "В следующем месяце они переезжают в новую квартиру."},
]

# ─────────────────────────────────────────────
# ПРЕДЛОЖЕНИЯ — B1
# ─────────────────────────────────────────────
B1_SENTENCES = [
    {"sentence": "Despite the challenges, she achieved her goals.", "translation": "Несмотря на трудности, она достигла своих целей."},
    {"sentence": "Technology has significantly improved our lives.", "translation": "Технологии значительно улучшили нашу жизнь."},
    {"sentence": "In my opinion, we should reduce plastic waste.", "translation": "По моему мнению, нам следует сократить использование пластика."},
    {"sentence": "Although it was raining, we decided to go for a walk.", "translation": "Хотя шёл дождь, мы решили пойти на прогулку."},
    {"sentence": "This opportunity requires a lot of experience.", "translation": "Эта возможность требует большого опыта."},
    {"sentence": "Society is becoming more aware of environmental problems.", "translation": "Общество всё больше осознаёт экологические проблемы."},
    {"sentence": "The result was more significant than we expected.", "translation": "Результат оказался более значительным, чем мы ожидали."},
    {"sentence": "I suggest we consider all the options before deciding.", "translation": "Я предлагаю рассмотреть все варианты перед принятием решения."},
    {"sentence": "He developed an effective method for solving this problem.", "translation": "Он разработал эффективный метод решения этой проблемы."},
    {"sentence": "Therefore, we need to support each other.", "translation": "Поэтому нам нужно поддерживать друг друга."},
    {"sentence": "The project involves people from different countries.", "translation": "Проект объединяет людей из разных стран."},
    {"sentence": "However, the situation is likely to change soon.", "translation": "Однако ситуация, вероятно, скоро изменится."},
    {"sentence": "Learning a language is a challenge worth taking.", "translation": "Изучение языка — это вызов, который стоит принять."},
    {"sentence": "We must protect the environment for future generations.", "translation": "Мы должны защищать окружающую среду для будущих поколений."},
    {"sentence": "She improved her English by watching films without subtitles.", "translation": "Она улучшила свой английский, просматривая фильмы без субтитров."},
]

# ─────────────────────────────────────────────
# ПРЕДЛОЖЕНИЯ — B2
# ─────────────────────────────────────────────
B2_SENTENCES = [
    {"sentence": "To a certain extent, social media has changed the way we communicate.", "translation": "В определённой мере социальные сети изменили то, как мы общаемся."},
    {"sentence": "Having said that, there are still significant risks involved.", "translation": "Тем не менее, существуют всё ещё значительные риски."},
    {"sentence": "The evidence suggests that climate change is inevitable without action.", "translation": "Доказательства свидетельствуют, что изменение климата неизбежно без действий."},
    {"sentence": "It goes without saying that collaboration is crucial for success.", "translation": "Само собой разумеется, что сотрудничество имеет решающее значение для успеха."},
    {"sentence": "The company established a comprehensive policy to mitigate risks.", "translation": "Компания установила всестороннюю политику для снижения рисков."},
    {"sentence": "She advocates for a more transparent approach to decision-making.", "translation": "Она выступает за более прозрачный подход к принятию решений."},
    {"sentence": "The impact of this phenomenon on society is ambiguous.", "translation": "Влияние этого явления на общество неоднозначно."},
    {"sentence": "We need to assess the consequences before implementing the plan.", "translation": "Нам нужно оценить последствия, прежде чем внедрять план."},
    {"sentence": "From her perspective, the most controversial issue is inequality.", "translation": "С её точки зрения, самым спорным вопросом является неравенство."},
    {"sentence": "The team collaborated effectively to achieve their goals.", "translation": "Команда эффективно сотрудничала для достижения своих целей."},
    {"sentence": "Success is determined by how well you adapt to change.", "translation": "Успех определяется тем, насколько хорошо ты адаптируешься к переменам."},
    {"sentence": "Pursuing your dreams requires dedication and hard work.", "translation": "Стремление к мечтам требует преданности и упорного труда."},
    {"sentence": "The negotiations led to a crucial agreement between the two sides.", "translation": "Переговоры привели к решающему соглашению между двумя сторонами."},
    {"sentence": "Evidence is needed to maintain a position in a debate.", "translation": "Для отстаивания позиции в дискуссии необходимы доказательства."},
    {"sentence": "Facilitating change in a large organization is a complex challenge.", "translation": "Содействие переменам в крупной организации — сложная задача."},
]

# ─────────────────────────────────────────────
# ПРЕДЛОЖЕНИЯ — C1
# ─────────────────────────────────────────────
C1_SENTENCES = [
    {"sentence": "All things considered, the policy has had a pervasive impact on society.", "translation": "Если взвесить всё, политика оказала повсеместное влияние на общество."},
    {"sentence": "The fact of the matter is that the paradigm has fundamentally shifted.", "translation": "Дело в том, что парадигма коренным образом изменилась."},
    {"sentence": "Needless to say, fostering creativity is intrinsic to a good education.", "translation": "Излишне говорить, что поощрение творчества является неотъемлемой частью хорошего образования."},
    {"sentence": "By and large, the rhetoric used in political discourse has become more ambivalent.", "translation": "В целом риторика в политическом дискурсе стала более амбивалентной."},
    {"sentence": "It is paradoxical that the more ubiquitous technology becomes, the more ephemeral our attention spans grow.", "translation": "Парадоксально, что чем более вездесущими становятся технологии, тем мимолётнее становится наше внимание."},
    {"sentence": "She elucidated her argument with such precision that no one could contradict it.", "translation": "Она так точно разъяснила свой аргумент, что никто не смог ему противоречить."},
    {"sentence": "Scrutiny of clandestine operations is crucial in a democratic society.", "translation": "Тщательное изучение тайных операций имеет решающее значение в демократическом обществе."},
    {"sentence": "Mitigating the exacerbating effects of climate change requires a comprehensive paradigm shift.", "translation": "Смягчение усугубляющихся последствий изменения климата требует всестороннего сдвига парадигмы."},
    {"sentence": "The dissemination of misinformation can perpetuate harmful stereotypes.", "translation": "Распространение дезинформации может увековечивать вредные стереотипы."},
    {"sentence": "By reconciling conflicting evidence, researchers were able to infer a groundbreaking conclusion.", "translation": "Согласовав противоречивые доказательства, исследователи смогли сделать революционный вывод."},
    {"sentence": "Notwithstanding the above, the intrinsic value of this seminal work cannot be overstated.", "translation": "Несмотря на вышесказанное, внутреннюю ценность этого основополагающего труда невозможно переоценить."},
    {"sentence": "The ability to discern nuance in complex discourse is a hallmark of advanced proficiency.", "translation": "Способность различать нюансы в сложном дискурсе — это признак высокого уровня владения языком."},
    {"sentence": "Pragmatism, rather than rhetoric, should guide our approach to resolving this paradox.", "translation": "Прагматизм, а не риторика, должен направлять наш подход к решению этого парадокса."},
    {"sentence": "The ephemeral nature of fame is corroborated by countless examples throughout history.", "translation": "Мимолётность славы подтверждается бесчисленными примерами на протяжении истории."},
    {"sentence": "Fostering an environment that discerns and articulates complex abstractions is no trivial task.", "translation": "Создание среды, которая распознаёт и чётко выражает сложные абстракции, — непростая задача."},
]

# Все по уровням
ALL_WORDS_BY_LEVEL = {
    "A1": A1_WORDS,
    "A2": A2_WORDS,
    "B1": B1_WORDS,
    "B2": B2_WORDS,
    "C1": C1_WORDS,
}

ALL_SENTENCES_BY_LEVEL = {
    "A1": A1_SENTENCES,
    "A2": A2_SENTENCES,
    "B1": B1_SENTENCES,
    "B2": B2_SENTENCES,
    "C1": C1_SENTENCES,
}


# Функция, которая закидывает все слова из списков выше в реальную базу данных (SQLite).
def init_words_to_db():
    # Импортируем функции из нашего файла базы данных (database.py).
    from database import add_word_to_db, add_sentence_to_db
    
    # Пробегаемся по словарю уровней и их слов (items() отдаёт пару: ключ-значение).
    for level, words in ALL_WORDS_BY_LEVEL.items():
        # Пробегаемся по каждому конкретному слову в списке уровня.
        for word_data in words:
            # Добавляем в данные слова информацию о его уровне (например, "A1").
            word_data["level"] = level
            # Отправляем слово в базу данных.
            add_word_to_db(word_data)
            
    # Делаем то же самое, но для предложений.
    for level, sentences in ALL_SENTENCES_BY_LEVEL.items():
        for sent_data in sentences:
            sent_data["level"] = level
            add_sentence_to_db(sent_data)