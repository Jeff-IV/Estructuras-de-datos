e1 = [5, 4, 3]
e2 = [99, 11, 8]
e3 = [0,  6, 7]
e4 = [65, 87, 476]
lista_con_listas = [e1,e2,e3,e4] 
#Tenemos que en cada posición de la lista tenemos otra lista con 3 valores (por lo que tendríamos una matriz), por lo que el primer indice sería una fila de la matriz lista_con_listas y el segundo sería una columna donde está alojado el dato que queremos IMPORTANTE: LAS COLUMNAS Y FILAS INICIAN EN 0
#ACCEDIENDO A UN DATO
print(lista_con_listas[0][2]) #retornaría el valor alojado en la columna 2 de la fila 0 en la matriz lista_con_listas
print(lista_con_listas[3][0]) #retornaría el valor alojado en la columna 0 de la fila 3 en la matriz lista_con_listas
#RECORRIENDO LA MATRIZ
salidas = [["00:05","LA622","Ciudad de México", "E12", "SALIDO"],["00:49","LA478","Bogotá","E09","SALIDO"],["01:40","CM276","Ciudad de Panamá","C06","CANCELADO"],["01:50","AV240","Bogotá","C05","SALIDO"],["02:05","LA97","Punta Arenas","P25","ATRASADO"],["03:37","CM498","Ciudad de Panamá","C09","EMBARCANDO"],["04:45","LA380","Arica","P21","ATRASADO"],["05:00","H2300","Arica","P23A","EMBARCANDO"]]
#Forma 1
for fila in salidas:
    for elemento in fila:
        print(elemento)
#Forma 2
filas = len(salidas)
columnas = len(salidas[0])
for i in range(filas):
    for j in range(columnas):
        print(salidas[i][j], end=" ")#usamos end=" " para que el print al finalizar no haga un salto de linea (predeterminado) sino que haga la instrucción dada, en este caso " "
    print(" ")
#BUSCANDO DATOS EN LA MATRIZ
resultados = [] #vamos a buscar qué vuelos tienen el estado "ATRASADO", guardaremos el código del vuelo de los que tengan este estado
for i in range(len(salidas)):
    if salidas[i][4] == "ATRASADO":
        resultados.append(salidas[i][1])
    else: 
        continue
else:
    print(resultados)

