#Recordar que una tupla es inmutable (no puede ser modificada) NOTA: una tupla no necesita los parentesis, no son obligatorios
Tupla = ("Toy Story",1995,"01:21",["animacion","comedia"])
#DESEMPAQUETANDO LA TUPLA
(nombre, anno, duracion, categorias) = Tupla
#INTERCAMBIANDO DATOS
print(nombre, anno)
nombre, anno, = anno, nombre
print(nombre, anno)
#RETORNANDO TUPLAS
def retornando_datos_aleatorios():
    a = "número random1"
    b = "número random2"
    c = "número random3"
    return (a,b,c)
dato1,dato2,dato3 = retornando_datos_aleatorios()
print(dato1)