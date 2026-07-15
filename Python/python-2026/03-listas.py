#en las listas pueden haber mas de un tipo de elemento
lista = [True,12,"hola mundo",123.123]
#printear lista con corchetes y para el elemento empezar desde el 0
print(lista[0])
print(lista[1])
print(lista[2])
print(lista[3])

#podemos tener sublistas a partir de :
#esto hace que te printee desde el 
#primer indice seleccionado hasta el penultimo seleccionado
print(lista[1:2])
#como cambiar de posicion el elemento dentro de una lista
lista[1] ="este elemnto fue cambiado"
#incluso cambiar un elemento por otra lista
lista[0] = [1,2,3,4,5]
print(lista)

lista_nueva= [1,2,3,4,1,1,2]
#agregar un elemento al final de la lista
lista_nueva.append(3)
print(lista_nueva)
#contar las veces que se repite un elemento en la lista
print(lista_nueva.count(3))
#esto nos da la posicion de un elemento
print(lista_nueva.index(4))
#eliminar la primera posicion de un elemento
lista_nueva.remove(3)
print(lista_nueva)