#Se puede ver el stack como una pila de cosas, tipo de dato abstracto, es una EDD de tipo LIFO (last in first out), tiene operaciones push(agregar un elemento al final del stack) y pop(eliminar el final del stack) USOS: se suele usar para el volver atras y volver adelante de los browser o aplicaciones
#Ejemplo: use stack apra saber si los parentesis se cierran y abren correctamente en las siguientes operaciones
s1 = "((3+4)*(8+3**2))"
s2 = "(3+4)*(8+3**2))"
s3 = "((3+4)*(8+3**2)"
s4 = ")(3+4)*(8+3**2)("
s5 = "(())())(()"
def revisar(cadena):
    lista_stack = []
    for car in cadena:
        if car == "(":
            lista_stack.append(car)
        elif car == ")":
            if len(lista_stack)>0:
                lista_stack.pop(-1)
            else:
                return "incorrecto"
    if len(lista_stack!=0):
        return "incorrecto"
    else: return "correcto"
print(revisar(s1))
print(revisar(s2))
#Implementemos stack con collections.deque (deck) agrega y elimina de forma rápida
from collections import deque
def revisar_con_deck(cadena):
    pila = deque()
    for car in cadena:
        if car == "(":
            pila.append(car)
        elif car == ")":
            if len(pila)>0:
                pila.pop() #IMPORTANTE: en deck pop no recibe parametros y siempre elimina al final del stack
            else: return "incorrecto"
    if len(pila)!=0: return "incorrecto"
    else: return "correcto"