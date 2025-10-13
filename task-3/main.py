#Тазиева Анастасия Вариант 2
f = open("text.txt", "r", encoding="UTF-8") #открываем файл
text = f.read() #читаем файл
words = text.split() #раскалываем текст на слова
print(len(words)) #выводим количество слов
f.close() #закрываем файл
