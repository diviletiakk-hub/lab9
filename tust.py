text = "Это пример текста. Этот текст предназначен для анализа. Анализ текста важен."

# Очистка и разбиение
words = text.lower().replace(".", "").split()

# Через словарь (Dict Comprehension)
word_freq = {word: words.count(word) for word in set(words)}

# Поиск максимума
most_common = max(word_freq, key=word_freq.get)

print(f"Словарь частот: {word_freq}")
print(f"Самое частое: {most_common} ({word_freq[most_common]} раз)")