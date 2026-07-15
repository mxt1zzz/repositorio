def funcion(x):
    return x + 10

y= funcion(5)
print(f"el resultado de la operación es {y}")
def saludo(nombre):
    print(f"hola,mi nombre es {nombre}")

saludo("tomas")

def suma ( a , b):
    return a+b

resultado = suma(2,3)
print(resultado)

def resta(a,b=5):
    return a-b

resultado=resta(5)
print(f"resultado:(b por defecto),{resultado}")

resultado2=resta(4,3)
print(f"resultado: (b personalizado){resultado2}")

def resta(a,b=5,c=1):
    return a-b+c

resultado3=resta(10)
print(resultado3)

def calcular_potencia(base, exponente):
    return base**exponente

resultado4=calcular_potencia(exponente=3,base=2)
print(resultado4)

#recursividad
def factorial_recursivo(n):
    if n ==1:
        return1
    else:
        return n + factorial_recursivo(n-1)
    
print(factorial_recursivo(5))

#serie de fibonacci
def fibonnacci_iterativo(n):
    a,b = 0, 1
    for _ in range(n):
        a,b =b,a + b
    return a

print(fibonnacci_iterativo(a))