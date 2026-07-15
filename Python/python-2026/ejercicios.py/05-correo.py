nombre = input("ingrese su primer nombre y su apellido")
nombre = nombre.strip()
nombre = nombre.replace(" ",".")
nombre = nombre.lower() 
correo = "@alumnos.ulagos.cl"
print(nombre + correo)