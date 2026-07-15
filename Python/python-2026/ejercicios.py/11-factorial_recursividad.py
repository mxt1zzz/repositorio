def factorial_iterativo(n):
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def factorial_recursivo(n):
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    
    # Caso base
    if n <= 1:
        return 1
    
    # Caso recursivo
    return n * factorial_recursivo(n - 1)


# --- Zona de Pruebas ---
if __name__ == "__main__":
    try:
        numero = int(input("Introduce un número entero no negativo: "))
        
        print(f"\n--- Resultados para {numero}! ---")
        print(f"Iterativo: {factorial_iterativo(numero)}")
        print(f"Recursivo: {factorial_recursivo(numero)}")
        
    except ValueError as e:
        print(f"Error: {e}")