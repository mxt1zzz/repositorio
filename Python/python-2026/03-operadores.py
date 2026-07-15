#suma
print(4+3)
#resta
print(4-3)
#multiplicacion
print(4*3)
#division
print(4/3)
#valor del residuo
print(4%2)
print(4%3)
#aproximar la division
print(10//2)
print(10//3)
#elevado
print(2**3)

a=10
b=5
c=4
d=10
print("=== OPERADORES DE COMPARACION ===")
print(a == b) #op igualdad
print(a != b) # op desigual , distinto o diferente
print(a > b)
print(a < b)
print(a >= b)
print(a<= b)


print("=== OPERADORES LOGICOS ===")
"""trabajaremos con el suguiente ejemplo:
tenemos un vehiculo que tenemos vencina (variable vencina) y una opcion 
que dice si esta encendido o no el vehiculo"""
bencina= False
encendido= True
edad = 19
#if= si
#else=sino


#utilizando el operador AND
if bencina and encendido: 
    print ("el vehiculo puede arrancar")
else:
    print("el vehiculo no puede arrancar")

#utilizando el operador or 
if bencina or encendido:
     print("el vehiculo puede arrancar")
else:
     print("el vehiculo no puede arrancar")


#utilizando el operador NOT junto and AND
if not bencina and encendido:
     print("el vehiculo puede arrancar")
else:
     print("el vehiculo no puede arrancar")

#utilizando el operador NOT and OR
if not bencina or encendido:
     print("el vehiculonpuede arrancar")
else:
     print("el vehiculo no puede arrancar")

#utilizando el operaor NOT , OR, AND

if (not bencina or encendido) or (encendido and edad >= 18):
    print("el vehiculo puede arrancar")
else:
     print("el vehiculo no puede arrancar")

#pip instal colorama