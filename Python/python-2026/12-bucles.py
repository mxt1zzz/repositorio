from colorama import init , Fore
print(Fore.CYAN + "=== BUCLES ===")

edad = 15
num = 0
"""while edad < 18:
    print("eres menor de edad , no puede manejar")

while True:
    print(num)
    num +=2 """

#bucle while
#inpresion de numeros de 0 al 100 

while num <= 100:
    print(num)
    num +=2
print(Fore.RED + "primer bucle terminado")

#impresion de numeros del 100 al 200 + condicion ELSE
while num <=200:
    print(num)
    num +=2
else:
    print("mi condicion es igual o mayor a 200")
print(Fore.CYAN + "SEGUNDO BUCLE TERMINADO")
#combinar un while con un if
while num <= 300:
    print (num)
    num +=2
    if num == 250:
        print("mi condicion es igual a 250")
print(Fore.LIGHTGREEN_EX + "tercer bucle terminado")
#utilizando el break
while num <= 400:
    print(num)
    num +=2
    if num == 350:
        print(Fore.MAGENTA + "SE DETIENE EL BUCLE")
        break
print(num)
print(Fore.CYAN + "cuarto bucle terminado")

num=0
while num <= 50:
    print(num)
    num +=1
    if num == 40:
        continue
    print(num)

#bucle infinito controlado
while True:
    parametro = input(">>>ingrese la contraseña:")
    if parametro == "exit":
        break
    else:
        print (parametro)

#buce FOR
#FOR n°1
print(Fore.GREEN + "=== BUCLES FOR ===")
for i in (1,2,3,4,5,6,7,8,9,10): #i = iterador
    print(i)

#iterador en lista
print(Fore.LIGHTMAGENTA_EX + "=== BUCLES FOR ===")
listita= [1,2,3,4,5,6,7,8,9,10]
for i in listita:
    print(i)
print(Fore.MAGENTA + "\n3° bucle for")
#iterar de una tercera forma
for i in range(1,100):
    print(i)