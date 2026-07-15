#lista de la temperatura
temperatura = [12.5 , 14.2 , 11.8]

#promediar 
promedio = sum(temperatura) / len(temperatura)

#diferencia entre el mayor y menor
max = 14.2
min =11.8
diferencia = max - min

print(temperatura)
print(promedio)
print(f"la temperatura maxima fue de : {max}")
print(f"la temperatura minima fue de : {min}")
print(f"la diferencia entre la t° max y min es :{diferencia:.1f}")