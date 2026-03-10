# с помощью доп with
# без до функции 
# r - 
# w
# a 

#name = open('proba.txt', 'w')
#name.write("Hello World")
#name.close()


with open('student.txt', 'w') as file:
    file.write("\nTatyna \nDiana \nTina \nPeri \nDaana")
    
with open('student.txt', 'r') as file:
    data = file.read()
    print(data)