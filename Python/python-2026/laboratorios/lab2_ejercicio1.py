
dato1= float(input("ingrese la primera cantidad"))
dato2= float(input("ingrese la segunda cantidad"))
dato3= float(input("ingrese la tercera cantidad"))
dato4= float(input("ingrese la cuarta cantidad"))
dato5= float(input("ingrese la quinta cantidad"))

registro_lluvia = [dato1 , dato2 ,dato3 ,dato4 ,dato5]

d1 = registro_lluvia[0]
d2 = registro_lluvia[1]
d3 = registro_lluvia[2]
d4 = registro_lluvia[3]
d5 = registro_lluvia[4]
print("la primera cantidad es : ", d1 )
print("la segunda cantidad es : ", d2 )
print("la tercera cantidad es : ", d3 )
print("la cuarta cantidad es : ", d4 )
print("la quinta cantidad es : ", d5 )
print("el promedio de la cantidad de lluvia es de : ", sum(registro_lluvia)/len(registro_lluvia))
print("el maximo del registro de lluvia es : ", max(registro_lluvia))
print("el minimo del registro de lluvida es :", min(registro_lluvia))
print("la brecha pluvial de la tormenta es :", max(registro_lluvia)-min(registro_lluvia))