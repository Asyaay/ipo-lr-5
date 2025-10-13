#Тазиева Анастасия Вариант 2
file = open("text.txt", "r", encoding="UTF-8") #открываем файл и читаем его
f = open('output.txt', 'w', encoding="UTF-8") #открываем файл и записываем в него
for line in file: #перебор строк в файле
    if len(line) > 5: #если длина строки больше 5, то
        f.write(line) #записываем строку
