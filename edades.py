print("Bienvenido")
while True:
    edad = int(input("Ingrese la edad: "))
    if not (edad<0 or edad>123):
        break
    print("Edad invalida")
if edad<=17 and edad>=0:
    print("Es menor de edad")
elif edad>=18 and edad<=59:
    print("Es adulto")
else:
    print("Es adulto mayor")

