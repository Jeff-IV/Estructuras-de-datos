#es una EDD no secuencial (no existe un orden entre los elementos), sus elementos no pueden estar repetidos IMPORTANTE: a un set no se puede utilizar el método add con una lista como argumento
#CREANDO UN CONJUNTO 
profesores = {"Jorge", "Cristian", "Valeria"}#datos directos
print(profesores)
conjunto_vacio = set()#conjunto vacío
lista_profes = ["Jorge","Cristina","Miguel"]
profesorsitos = set(lista_profes)#a partir de un iterable 
print(profesorsitos)
#Hash: Número entero que resulta de aplicar una funcion de hash(funcion que recibe cualquier elemento y devuelve un entero en un rango acotado; se genera muy rápido, no genera colisiones(o muy poco probable)) en un elemento. Para qué sirve: Para darle un valor de hash a cada elemento y utlizarlo como su posicion en la EDD. No se puede calcular hash para tipos mutables 
#OPERACIONES CON CONJUNTOS
mezcla = {"Chile",8,4.15,"Abril",(3,5),"2022","MOOC"}
largo = len(mezcla)#cantidad de elementos en el conjunto
print(largo)
print("Abril" in mezcla)#saber si existe un elemento en un set, en caso que sí True en el contrario False
print(2022 in mezcla)
for elemento in mezcla: #recorriendo el conjunto elemento x elemento 
    print(elemento) 
#en que orden se recorre? el orden no es necesariamente el mismo de como se ingresaron, mientras no se modifique el set el orden siempre será el mismo
#METODOS PARA SET
opciones = {"si","no"}
print(opciones)
opciones.add("no se")#cuando se agrega un elemento al set, la composicion del set puede cambiar, no necesariamente se agregaría al final 
print(opciones)
opciones.add("no")#cuando se agrega un elemento que ya existe, la composición del conjunto (o el orden) no cambia
opciones.remove("si")#se elimina el elemento del set, en caso de que no exista en el set saltará un error
print(opciones)
opciones.discard("si")#se elimina el elemento del set, pero en caso de que no exista, el programa continuará su funcionamiento
#UNION DE CONJUNTOS: elementos que aparezcan por lo menos en uno de los conjuntos
otoño = {"Mar", "Abr", "May", "Jun"}
invierno = {"Jun", "Jul", "Ago", "Sep"}
oterno = otoño | invierno#uniendo los dos conjuntos
print(oterno)
oterno2 = otoño.union(invierno)#otra forma de unir los conjuntos
print(oterno2)
#INTERSECCION DE CONJUNTOS: elementos que aparezcan en ambos conjuntos
solsticio = otoño & invierno#interseccionando los set
print(solsticio)
solsticio2 = otoño.intersection(invierno)#otra forma de interseccionar los set
print(solsticio2)
#DIFERENCIA DE CONJUNTOS: elementos que se encuentren en el primer conjunto pero no en el segundo
solotoño = otoño - invierno
print(solotoño)
solotoño2 = otoño.difference(invierno)
print(solotoño2)
#DIFERENCIA SIMETRICA DE CONJUNTOS: elementos que se encuentren en solo uno de los conjuntos
puros = otoño ^ invierno
print(puros)
puros2 = otoño.symmetric_difference(invierno)
print(puros2)
#APLICACIONES DE SET
verano = ["acelga", "apio", "espinaca", "repollo", "lechuga"]
otoño = ["acelga", "ajo", "apio","cebolla","lechuga","papa"]
invierno = ["pimenton", "acelga", "ají", "espinaca", "lechuga"]
primavera = ["albahaca", "acelga", "cebolla", "lechuga", "tomate"]
#A)cuantas plantas distintas hay B)que plantas se pueden sembrar todo el año C)que plantas son exclusivas de primavera y verano
verano, otoño, invierno, primavera = set(verano), set(otoño), set(invierno), set(primavera)#creando los respectivos conjuntos a partir de su respectivo iterable
total_plantas = verano | otoño | invierno | primavera#A)
print(total_plantas)
plantas_para_sembrar_siempre = verano & otoño & invierno & primavera #B)
print(plantas_para_sembrar_siempre)
exclusivas_pyv = (primavera | verano) - invierno - otoño
print(exclusivas_pyv)
#para eliminar duplicados. Cuantas palabras distintas se usan en el texto?
texto = "No diré anda en particular, solo vine a hablar en singular, tanta vuelta que quiero alcanzar sin volverme un cantante de pop bipolar, un butaco, la come trapo y a tomar, los tiro del barco pa verlos ahogar, quedate callador, te coso la boca, yo hago lo que toca pa verte llorar, levanto botellas pensando en el rap, la mente en brasil con macoña fluvial, los mochos anchos, mañas de borracho, estirando el paso pa enterrarte el puñal, las fumas a oscyuras son las que me ayudan con vueltas malucas duras de olvidar, decilo mi h que es lo que se hace, pase lo que pase solo hay que cantar, si sabe? silencio cuando grabo si sabe?, yo no hablo hasta que acabe si sabe?, tanta salsa en el plato no cabe, no cabe"
lista_texto = texto.lower().replace(",","").replace("?","").split(" ")
conjunto = set(lista_texto)
print(f"Palabras en el conjunto: {conjunto}")
print(f"Cantidad de palabras en el conjunto: {len(conjunto)}")
#PONGAMOS A PRUEBA LA VELOCIDAD ENTRE UN SET Y UNA LISTA
from time import time
ELEMENTOS = 10**7
ELEMENTO_A_BUSCAR = ELEMENTOS//2
lista_gigante = list(range(ELEMENTOS))
set_gigante = set(range(ELEMENTOS))
tiempo_inicio = time()
ELEMENTO_A_BUSCAR in set_gigante
tiempo_termino = time()
tiempo_set = tiempo_termino - tiempo_inicio
print(f"set: Busqueda demoró: {tiempo_set:.6f} segs.")
tiempo_inicio2 = time()
ELEMENTO_A_BUSCAR in lista_gigante
tiempo_termino2 = time()
tiempo_lista2 = tiempo_termino2 -tiempo_inicio2
print(f"list: Busqueda demoró: {tiempo_lista2:.6f} segs.")