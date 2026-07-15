#tupla tipo string
estudiantes = ("matias","francisco","alan","maykol")

print(type(estudiantes))
#creando una tupla compleja de datos estructurados
datos= ([1,2,3,4,5],("queilen","castro"),("universidad de los lagos","AIEP"))
print(datos[0])

lista_asignatura= ["programacion","quimica","introduccion a las matematicas"]

lista_asignatura.pop()
print(f"lista con ultimo elemento elimindo{lista_asignatura}")

#¿que pasa si elimino el ultimo elemento de una tupla
"""estudiantes.pop()
print(f"tupla con el ultimo elemento eliminado{estudiantes}")"""

#ocuparemos el metodo index para consultar la posicion de un estudiante
print(estudiantes.index("matias"))

print(sorted(estudiantes))