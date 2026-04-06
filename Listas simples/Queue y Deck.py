#un queue es como una fila de un supermercado, tipo de dato abstracto, es una EDD de tipo FIFO (first in first out), tiene operaciones para agregar al final (llamado "enqueue") y para eliminar el primer elemento (llamdo "dequeue")
#IMPLEMENTACION CON LISTAS SIMPLES
#Tenemos x jugadores que van a jugar un juego por turnos
jugadores = ["Sandra", "Felipe","Miguel","Julieta"]
while jugadores!=[]:
    jugador = jugadores.pop(0)
    decision = input(jugador+ ": quieres retirarte (R) o seguir jugando(S)? ")
    if decision == "S":
        print("**Turno de ",jugador,"***")
        #aquí pos se harían las jugadas del juego que no me importan
        jugadores.append(jugador)
print("No quedan más jugadores! :/")
#IMPLEMENTACION CON collections.deque
from collections import deque
jugadores = ["Sandra", "Felipe","Miguel","Julieta"]
d = deque(jugadores)
while len(d)!=0:
    jugador = d.popleft()#elimina el primer elemento del deck
    decision = input(jugador+": quieres retirarte (R) o seguir jugando (S)?")
    if decision == "S":
        print("***Turno de ",jugador,"***")
        d.append(jugador)
print("No quedan más jugadores! ;(")
#IMPORTANTE: PARA CREAR UN DECK TENGO QUE CREARLO VACÍO O A PARTIR DE UN ITERABLE (lista o string) 
deck = deque()#creando un deck vacío
lista, cadena = [1,2,3,4], "Faker the best player of all time la jodida cabra en mis books"
#CREANDO UN DECK CON UN ITERABLE
deck1 = deque(lista)
deck2 = deque(cadena)
print(deck1)
#METODOS DECk
x = "hola"
len(deck)#retorna la cantidad de elementos del deck
deck.append("miguel")#agregando al final del deck
deck.appendleft(x)#agregando al inicio del deck
deck.pop()#elimina el elemento al final del deck y retorna el elemento
deck.popleft()#elimina el elemento al inicio del deck y retorna el elemento
deck.count("hola")#retorna la cantidad de veces que se encuentra el argumento en el deck
deck.insert(1,x)#inserta en la posicion i (i diferente al inicio o final) el elemento x en el deck (que no sea el inicio o fin)
print(deck)
deck.reverse()#invierte el orden de los elementos en el deck
print(deck)
deck.rotate(2)#rota en n pasos a la derecha el deck
print(deck)
