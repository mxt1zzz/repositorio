mañana= float(input(" ingrese los gb usado en la mañana " ))
mediodia= float(input (" ingrese los gb usado en el medio dia "))
tarde = float(input (" ingrese los gb usado en la tarde "))
noche = float(input(" ingrese los gb usado en la noche "))
gb = [mañana, mediodia , tarde , noche]
mañana= gb[0]
mediodia = gb[1]
tarde = gb[2]
noche = gb[3]
promedio = sum(gb)/len(gb)
diferencia= max(gb)-min(gb)

print(f"Mañana: {gb[0]} GB")
print(f"Mediodía: {gb[1]} GB")
print(f"Tarde: {gb[2]} GB")
print(f"Noche: {gb[3]} GB")
print(f"el promedio de los gb usados es de : {promedio}")
print(f"la diferencia entre el max y el min de los gb usados es : {diferencia}")