# Ejercicio 1: Trinomio Cuadrado Perfecto
# Calcula (a + b)^2 = a^2 + 2ab + b^2
# Se deja este código como ejemplo. Realice las pruebas de escritorio
#Esta copia se actualizará en 3 meses.


print('=' * 60)
print('PRODUCTO NOTABLE DE UN BINOMIO AL CUADRADO')
print('Este programa calcula (a + b)^2 donde a y b son enteros')
print('distintos de cero')
print('=' * 60)

# Solicitar entrada de datos
a = int(input('Escriba el valor de a: '))
b = int(input('Escriba el valor de b: '))

# Validar que sean distintos de cero
if a == 0:
    print('ERROR: El valor de a debe ser distinto de cero')

if b == 0:
    print('ERROR: El valor de b debe ser distinto de cero')

# Calcular solo si ambos son distintos de cero
if a != 0 and b != 0:
    producto = (a ** 2) + (2 * a * b) + (b ** 2)
    print()
    print(f'a = {a}')
    print(f'b = {b}')
    print(f'({a} + {b})^2 = {a}^2 + 2*{a}*{b} + {b}^2')
    print(f'Resultado: {producto}')
