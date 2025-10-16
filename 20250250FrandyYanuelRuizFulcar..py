"""
1: Calculadora de Números:crea un programa que permita realizar diversas operaciones con dos números 
que se introducen por el teclado. Multiplicación, división, suma, resta, 
módulo o resto, raíz cuadrada y potencia.
"""

import math

print("="*50)
print("CALCULADORA DE NÚMEROS")
print("="*50)

try:
    
    num1 = float(input("\nIngrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))
    
    
    print("\n--- OPERACIONES DISPONIBLES ---")
    print("1. Suma (+)")
    print("2. Resta (-)")
    print("3. Multiplicación (×)")
    print("4. División (÷)")
    print("5. Módulo/Resto (%)")
    print("6. Potencia (^)")
    print("7. Raíz cuadrada")
    print("8. Todas las operaciones")
    
    
    opcion = input("\nSeleccione una operación (1-8): ")
    
    print("\n--- RESULTADO ---")
    
    if opcion == "1":
        resultado = num1 + num2
        print(f"{num1} + {num2} = {resultado}")
    
    elif opcion == "2":
        resultado = num1 - num2
        print(f"{num1} - {num2} = {resultado}")
    
    elif opcion == "3":
        resultado = num1 * num2
        print(f"{num1} × {num2} = {resultado}")
    
    elif opcion == "4":
        if num2 != 0:
            resultado = num1 / num2
            print(f"{num1} ÷ {num2} = {resultado}")
        else:
            print("Error: No se puede dividir por cero")
    
    elif opcion == "5":
        if num2 != 0:
            resultado = num1 % num2
            print(f"{num1} % {num2} = {resultado}")
        else:
            print("Error: No se puede calcular módulo con divisor cero")
    
    elif opcion == "6":
        resultado = num1 ** num2
        print(f"{num1} ^ {num2} = {resultado}")
    
    elif opcion == "7":
        if num1 >= 0:
            resultado1 = math.sqrt(num1)
            print(f"√{num1} = {resultado1:.4f}")
        else:
            print(f"√{num1} = No se puede calcular (número negativo)")
        
        if num2 >= 0:
            resultado2 = math.sqrt(num2)
            print(f"√{num2} = {resultado2:.4f}")
        else:
            print(f"√{num2} = No se puede calcular (número negativo)")
    
    elif opcion == "8":
        print(f"Suma: {num1} + {num2} = {num1 + num2}")
        print(f"Resta: {num1} - {num2} = {num1 - num2}")
        print(f"Multiplicación: {num1} × {num2} = {num1 * num2}")
        
        if num2 != 0:
            print(f"División: {num1} ÷ {num2} = {num1 / num2}")
            print(f"Módulo: {num1} % {num2} = {num1 % num2}")
        else:
            print("División: No se puede dividir por cero")
            print("Módulo: No se puede calcular con divisor cero")
        
        print(f"Potencia: {num1} ^ {num2} = {num1 ** num2}")
        
        if num1 >= 0:
            print(f"Raíz cuadrada de {num1} = {math.sqrt(num1):.4f}")
        else:
            print(f"Raíz cuadrada de {num1}: No disponible (negativo)")
        
        if num2 >= 0:
            print(f"Raíz cuadrada de {num2} = {math.sqrt(num2):.4f}")
        else:
            print(f"Raíz cuadrada de {num2}: No disponible (negativo)")
    
    else:
        print("Error: Opción inválida. Debe seleccionar entre 1 y 8")

except ValueError:
    print("Error: Debe ingresar números válidos")
except Exception as e:
    print(f"Error inesperado: {e}")