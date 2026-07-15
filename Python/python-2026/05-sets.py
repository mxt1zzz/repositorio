#el conjunto es una lista desordenada, los cuales no se pueden repetir
conjunto={"manzana","platano","pera","manzana","naranja","pera"}
print(conjunto)

a=set("paralelepipedo")
print(a)
#es mutable , osea que cambia
a.add("g")
print(a)
#como hacerlo inmutable
b=frozenset("perro")
print(b)
#b.add("g")
#print(b)
miset={1,2,3,4,5}.intersection({3,4,5,6,})
print(miset)
