"""Una bodega tiene:
[25, 18, 30, 12, 40]
a) Guarde los datos en una lista.
b) Muestre el primer elemento.
c) Muestre el último elemento.
d) Calcule el promedio.
e) Encuentre el máximo y el mínimo."""
bodega= [25,18,30,12,40]
d1 = bodega[0]
d2 = bodega[1]
d3 = bodega[2]
d4 = bodega[3]
d5 = bodega[4]
print("el primer elemento es :", d1)
print("el ultimo elemento es :", d5)
print(f"el promedio de los elementos es {sum(bodega)/len(bodega)}")
print(f"el elemento maximo es {max(bodega)}")
print(f"el elemento minimo es : {min(bodega)}")