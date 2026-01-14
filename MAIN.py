import os
os.system('cls')
# def calc (x ,y , op="+"):
#     if op=="+":
#         return x + y
#     if op=="-":
#         return x - y
#     if op=="*":
#         return x * y
#     if op=="/":
#         return x / y


# # def input_your_name():
# #     name=input("skriv ditt namn:")
# #     if name == "":
# #         return "(anonym)"
# #     else:
# #         return name

# while True:      
#     # name = input_your_name()

#     # print (f"Vällkommen tillbaka {name}")

#     x= int(input("skriv x:"))
#     y= int(input("skriv y:"))
#     op=input("räkna(+,-,*,/):")

#     result=calc(x,y,op)
#     print(result)

#1 

# def plus (x,y):
#     return x+y

# x= int(input("skriv x:"))

# y= int(input("skriv y:"))

# print(plus(x,y))

#2

# def input_your_name(): 
   
#     name = input("skriv ditt namn:")

#     if name == "":  
 
#         return "(anonym)"

#     else:

#         return name

# while True:  

#     name = input_your_name()

#     print (f"Vällkommen tillbaka {name}")

#3

# def lagg_till_namn(lista, namn):
#     lista.append(namn)
#     return lista

# def ta_bort_namn(lista, namn):
#     if namn in lista:
#         lista.remove(namn)
#     return lista

# def andra_namn(lista, gammalt_namn, nytt_namn):
#     if gammalt_namn in lista:
#         index = lista.index(gammalt_namn)
#         lista[index] = nytt_namn
#     return lista


# namn_lista = []

# while True:
#     print("\n1. Lägg till namn")
#     print("2. Ta bort namn")
#     print("3. Ändra namn")
#     print("4. Visa lista")
#     print("5. Avsluta")

#     val = input("Välj ett alternativ: ")

#     if val == "1":
#         namn = input("Ange namn: ")
#         namn_lista = lagg_till_namn(namn_lista, namn)

#     elif val == "2":
#         namn = input("Ange namn att ta bort: ")
#         namn_lista = ta_bort_namn(namn_lista, namn)

#     elif val == "3":
#         gammalt = input("Ange namn som ska ändras: ")
#         nytt = input("Ange nytt namn: ")
#         namn_lista = andra_namn(namn_lista, gammalt, nytt)

#     elif val == "4":
#         print("Namn i listan:", namn_lista)

#     elif val == "5":
#         break

#     else:
#         print("Ogiltigt val")


# #4
# def calc (x ,y , op="+"):
#     if op=="+":
#         return x + y
#     if op=="-":
#         return x - y
#     if op=="*":
#         return x * y
#     if op=="/":
#         return x / y

# while True:      

#     x= int(input("skriv x:"))
#     y= int(input("skriv y:"))
#     op=input("räkna(+,-,*,/):")

#     result=calc(x,y,op)
#     print(result)