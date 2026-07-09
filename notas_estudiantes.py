import random

# Corrección 1: Usar 'while' para insistir en el error y 'return' para devolver la nota
def validar_notas(a, b, i):
    x = float(input(f"Ingrese la nota {i+1} del estudiante: "))
    while x < a or x > b:
        print(f"ERROR: Ingrese notas entre {a} y {b}")
        x = float(input(f"Ingrese la nota {i+1} del estudiante: "))
    return x  # ¡Crucial para que 'nota' reciba el valor!

notas = []
n = 0

while n <= 0:
    n = int(input("Ingrese la cantidad de estudiantes: "))
    if n <= 0:
        print("ERROR: la cantidad debe ser mayor a cero")

op = 0
print("\nOp 1: Ingresar notas por teclado | Op 2: Ingresar notas random")
while op < 1 or op > 2:
    op = int(input("Ingrese su opcion: "))
    if op < 1 or op > 2:
        print("ERROR: la opcion debe ser 1 o 2")

# --- LLENADO DEL VECTOR ---
if op == 1:
    for i in range(n):
        nota = validar_notas(1.0, 7.0, i)
        notas.append(nota)
elif op == 2:
    for i in range(n):
        nota = round(random.uniform(1.0, 7.0), 1)
        notas.append(nota) 

print("\nNotas registradas:", notas)

# --- PROCESAMIENTO DE LOS DATOS (Afuera de los bucles de llenado) ---

# Corrección 2: Encontrar la nota mayor real de la lista y contar cuántos la tienen
nota_mayor = max(notas)
cant_nota_mayor = notas.count(nota_mayor)

# Inciso B: Contador para notas menores a 4.0
contador_menor_4 = 0
for nota in notas:
    if nota < 4.0:
        contador_menor_4 += 1

# Corrección 3: Calcular el promedio de las notas >= 5.0
suma_notas_5 = 0
cant_notas_5 = 0

for nota in notas:
    if nota >= 5.0:
        suma_notas_5 += nota
        cant_notas_5 += 1

# Evitamos dividir por cero si nadie sacó más de 5.0
if cant_notas_5 > 0:
    promedio_mayores_5 = suma_notas_5 / cant_notas_5
else:
    promedio_mayores_5 = 0.0

# --- MOSTRAR RESULTADOS ---
print("\n--- RESULTADOS ---")
print(f"a) La nota mayor del curso fue {nota_mayor} y la obtuvieron {cant_nota_mayor} estudiante(s).")
print(f"b) Cantidad de estudiantes con nota menor a 4.0: {contador_menor_4}")
print(f"c) El promedio de las notas mayores o iguales a 5.0 es: {promedio_mayores_5:.1f}")