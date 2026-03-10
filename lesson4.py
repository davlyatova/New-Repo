#tuple - кортеж
#dict - словарь
#set - множество

#tuple - кортеж
# list - список[]
#tuple - кортеж()
#list - изменяемый тип данных
#tuple - изменяемый тип данных

#student_list = ["Askar", "asel", "sema"]
#student_tuple = ("Askar", "Asel", "Nur")
#print(student_list)
#print(student_tuple)

#student_tuple.append("Askar")  не работает 

#dict 
#1) Сщздаётся с помщью фигурных скобок
#2) позволяет хранить данные ввиде ключа и значение
#3) Не имеет значения 
# ключ: знвчение


#me = {"age": 21, 
     # "favorite_movie": "Titanic", 
     #"hobby": "спать",
      #"favorite_book": "Путиводитель мусульманки",
      #"favorite_music": "adjara gudju"}
#print(me)

#me["name"] = "Tatyna" # для добавления
#print(me)
 
#me["favorite_music"] = "sailormoon" # для изменениия 
#print(me)

#me.pop("favorite_music") #для удаления
#print(me)

# set - множество - {}
# frozenset - множество
# set - уникальный, не имеет порядка, не может хранить дублирующие значения, 
#nfrozenset - уникальный, не имет порядка, не может хранить дублирующиеся значения
# неизменяемое мноэество создаёт фрозенсет

students_set = {"Askar", "Eli", "Bobo", "Nur", "Sema"}
print(students_set)
students_set.add("Diana")
print(students_set)