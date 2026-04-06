#EDD no secuencial, no tiene un orden aparente, la lalve se asocia a un valor de hash por el cual busca al elemento de forma rápida (no pueden haber dos llaves iguales pro lo mismo), para poder almacenar un dato en la llave, este dato debe ser hasheable, el valor puede ser cualquier elemento, no tiene restricciones.
#CREANDO UN DICCIONARIO
diccionario = {}#creamos un diccionario vacío
diccionario = dict()#otra forma de crear un diccionario vacío
print(diccionario)
profesores = {"intro":"Jorge", "Progra":"Valeria", "SisOp":"Cristian"}#creando un diccionario con datos directos
print(profesores)
mezcla = {"Pais":"Chile", 8:4.15, (4,2022):["Abril", "Año"]}#el tipo de la clave no está restringido a solo strings.
print(len(profesores))#conocer la cantidad de elementos en el diccionario
print(profesores["intro"])#retorna el valor asociado a la lalve "intro"
print(mezcla[(4,2022)][1])#retorna el valor asociado a la llave (4,2022) y en este caso se va a la posición 1 de la lista 
#RECORRER DICCIONARIO DE MANERA SISTEMATICA
mezcla = {"chile":8, 4.15:"Abril", (3,5):["2022", "MOOC"]}
for elemento in mezcla:
    print(elemento)#imprimimos las llaves existentes en el diccionario
for elemento in mezcla.keys():#usamos el iterable entregado por mezcla.keys() para recorrer las llaves en el diccionario
    print(elemento) 
#--------------------IMPORTANT:  ESTE PROCESOS ES POCO COMÚN Y MUY LENTO ----------------------------------------------
for elemento in mezcla: #imprimimos los valores en el diccionario gracias a sus llaves
    print(mezcla[elemento])
for elemento in mezcla.values():#recorremos el iterable mezcla.values() con todos los valores del diccionario
    print(elemento)
#----------------------------------------------------------------------------------------------------------------------
for x,z in mezcla.items(): #recorremos el iterable con las tuplas dadas por mezcla.items() con cada llave y valor (x sería el valor [0] de la tupla y z sería el valor [1])
    print(f"{x} -> {z}")
#OPERACIONES CON DICCIONARIOS
"chile" in mezcla#busca si existe la llave "chile" en el diccionario, en caso de que si True, en caso contrario False IMPORTANTE: in busca en las llaves del diccionario, no en los valores. La busqueda es muy rápida ya que lo hace por su número de hash
print(mezcla[4.15])#imprime el valor asociado a la llave 4.15, si la llave no existe saltará un KeyError
mezcla["L"] = "Lunes"#añadiendo un nuevo elemento llave-valor al diccionario
mezcla["chile"] = "Mexico wey"#cambiando el valor asociado a una llave existente
mezcla.update({"S":"Sabado", "M":"Martes"})#añadiendo más de un elemento llave-valor al diccionario 
print(mezcla)
mezcla.get("chile")#retorna el valor asoaciado a la llave entregada como argumento, en caso de no existir dicha llave retorna None
valor_asoaciado_antes_eliminar = mezcla.pop("chile")#retorna el valor asociado a la llave y elimina la asociación llave-valor del diccionario 
print(valor_asoaciado_antes_eliminar)
print(mezcla)
#APLICACIONES DE DICCIONARIOS
#Usaremos diccionarios para conversión de monedas, frecuencia de palabras y registros de estudiantes
#CONVERTIR UNA MONEDA A DIFERENTES MONEDAS INTERNACIONALES
monedas ={ "EUR": ("Euro", 913.33), "USD":("Dolar", 819.90), "GBP": ("Libra", 1054.99),
    "PEN":("Sol", 239.07), "BOB":("Boliviano", 118.76)
}
pesos = int(input("Pesos: "))
moneda = input("Moneda destino: ")
if moneda in monedas:
    print(f"{pesos} pesos --> {pesos/monedas[moneda][1]} {monedas[moneda][0]}")
else:
    print("Conversion desconocida!")
    
#CUANTO SE REPITE CADA PALABRA
texto = "Ayer le dieron a tal no me lo esperaba, no es que ahora sea normal es que era una gueva que son cosas de azar que son planes de arriba dios salve la maria, salvese quien pueda si fuera contador la arena te contaría pero como soy rapper a punta de lapiz to el día, pa esto naci como la ley pal rico usted pa hablar de mí y pal uno contra cinco, manos untadas casi todos los que conozco, más estudios web cam que cosechas por esta fechas"
repeticiones = dict()
palabras = texto.lower().replace(",","").split()
for palabra in palabras:
    if palabra not in repeticiones:
        repeticiones[palabra] = 1
    else:
        repeticiones[palabra] += 1
print(repeticiones)

#BASE DE DATOS DE ESTUDIANTES
curso = {"972-1": ("Jude Bellingham", [3,4,5]),
    "876-3": ("Joby Bellingham", [5,5,5]),
    "765-4": ("Luka Modric", [4,4,4]),
    "391-2": ("Kilyan Mbappe", [5,5,5])
}
#obtengamos el promedio de puntajes de la tercera nota 
prom = 0
for v in curso.values():
    prom += v[1][2]
prom = prom/len(curso)
print(f"El promedio del tercer puntaje es {prom}")
#obtengamos los datos de un estudiante por su llave
codigo = input("Consultar por codigo de alumno: ")
if codigo in curso:
    print(curso[codigo]) 