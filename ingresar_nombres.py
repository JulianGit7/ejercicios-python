n = int(input("Ingrese los alumnos que quiere ingresar: "))
lista_estudiantes = []
for i in range(n):
    nombre = input(f"Ingrese nombre del estudiante {i+1}: ")
    lista_estudiantes.append(nombre)
print("Lista de estudiantes: ")
print(lista_estudiantes)
