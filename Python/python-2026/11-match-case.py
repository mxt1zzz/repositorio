print("====MENU====")
print("1) Hamburguesa")
print("2) Pizza")
print("3) completo italiano")

opcion = input(" por favor , elige una opocion(1-3): ")

match opcion:
    case "1":
        print("has elegido una gamburguesa. precio: $5000")
    case "2":
        print("has elegido la pizza. precio: $7500")
    case "3":
        print("has elegido completo. precio: $2500")
    case _:
        print("opcion no valida. por favor, elige una opcion entre 1 y 3")
mes = input("ingrese el mes que desa saber la etapa del año: ")
match mes:
    case 12| 1 | 2:
        print("verano")
    case 3 | 4 | 5:
        print("otoño")
    case 6 | 7 | 8:
        print("invierno")
    case 9 | 10 | 11:
        print("primavera")
    case _:
        print("mes invalido")

hora = 18
match hora:
    case h if 0 <= h <6:
        print("buenas mañanas")
    case h if 6<= h <12:
        print("buenos dias")
    case h if 12 <= h <18:
        print("buenas tardes")
    case h if 18 <= h <24:
        print("buenas noches")
    case _:
        print("no hay saludo")

x= [1,2,3]
match x:
    case[a,b,c]: #desagrupar valores de la lista x
        print(f"elementos de la lista x: {a},{b},{c}")
datos= {
        "nombre":"victor",  
       "edad": 31
}
match datos:
    case{"nombre": n , "edad": e}:
        print(f"nombres: {n}, edad: {e}")
valor=6
match valor:
    case x if x % 2 == 0:
        print(f"{valor} es un numero par")
    case x if x % 2 !=0:
        print(f"{valor} no es par")