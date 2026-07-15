from colorama import init , Fore
init()
print(Fore.RED + "texto rojo")
print(Fore.BLUE + "texto azul")
print(Fore.YELLOW + "texto amarillo")
print(Fore.GREEN + "texto verde")

print(Fore.GREEN + "/n=== utilizando if y else ===")



licencia = True
edad=18
automovil = True

if licencia and edad >= 18:
    print(Fore.LIGHTCYAN_EX + "puede conducir")
elif automovil:#en otros lenguajes como C elif = else if
    print(Fore.LIGHTGREEN_EX + "tengo automovil, pero no puedo conducir porque no soy mayor de edad y no tengo licencia")
else:  
    print(Fore.LIGHTBLUE_EX + "no puede conducir un automovil")

