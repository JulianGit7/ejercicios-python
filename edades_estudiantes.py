n = int(input("Ingrese la cantidad de estudiantes: "))
lista_edades = []
for i in range (0,n):
    while True:
        edad = int(input(f"Ingrese la edad del estudiante {i+1}: "))
        if not (edad < 17 or edad >123):
            break    
    lista_edades.append(edad)
print("Las edades son:")
print(lista_edades)
