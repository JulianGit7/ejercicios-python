#Desarrolle un programa en Python que permita ingresar un N cantidad
#de edades por teclado a un arreglo e indique:
#a) Promedio de edades
#b) Edad mayor y menor
#c) Cantidad de adulto mayores
def validar_edad(a,b,i):
    x = int(input(f"Ingrese la edad de la persona {i+1}: "))
    while x<a or x>b:
        print("ERROR: ingrese una edad de rango 0 a 120")
        x = int(input(f"Ingrese la edad de la persona {i+1}: "))
    return x
edades = []
suma =  0
may = -999999
men = 999999
contador = 0
n = 0
while n<=0:
    n = int(input("Ingrese la cantidad de personas: "))
    if n <= 0:
        print("ERROR: ingrese un valor mayor a 0")
for i in range(n):
    edad = validar_edad(0,120,i)
    edades.append(edad)
    suma = suma + edad
    if edad>may:
        may = edad
    if edad<men:
        men = edad
    if edad>=60:
        contador = contador + 1
promedio = suma/n
print("Edades: ",edades)
print("El promedio de edades es: ",promedio)
print("La edad mayor es: ",may)
print("La edad menor es: ",men)



    