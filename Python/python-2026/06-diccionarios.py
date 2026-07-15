#diccionarios
#esto es un diccionario vacio
{}
#lista llena
diccionario = {1:"uno",2:"dos"}
print(diccionario)
print(diccionario[1])
diccionario[3]="tres"
#printea las keys
print(diccionario.keys())
#printea los values 
print(diccionario.values())
#printea los pares de keys y values
print(diccionario.items())
#si se cambia un elemento aun cuando este este guardado dentro de una variables ,
#este mismo se cambiara igual
claves=diccionario.values()
print(claves)
diccionario[1]= "one"
print(claves)
#para eliminar una clave y su valor
diccionario.pop(2)
print(diccionario)