valor1= float(input("ingrese el primer tiempo de respuesta"))
valor2= float(input("ingrese el segundo tiempo de respuesta"))
valor3 = float(input("ingrese el tercer tiempo de respuesta"))
lista = [valor1 , valor2 , valor3 ]
promedio= sum(lista) / len(lista)
valormax= max(lista)
valormin= min(lista)
brecha = valormax - valormin
print(f"{lista}")
print(f"el tiempo promedio del tiempo de respuesta es :{promedio}")
print(f"la brecha es: {brecha}")
print(f"el tiempo maximo de respuesta es : {valormax}")
print(f"el tiempo minimo de respuesta es : {valormin}")