editor = TextEditor()
history = History()

# Шаг 1: Написали первый текст и сохранили его
editor.write("Привет ")
history.backup(editor.save()) 

# Шаг 2: Дописали текст
editor.write("мир! Как дела?")
editor.show()  # Вывод: Текст на экране: 'Привет мир! Как дела?'

# Шаг 3: Нажали "Отмена" (Ctrl+Z)
editor.restore(history.undo())
editor.show()  # Вывод: Текст на экране: 'Привет '