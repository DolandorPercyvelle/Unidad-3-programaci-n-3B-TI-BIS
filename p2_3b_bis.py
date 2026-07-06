'''
Crear un programa que calcule e imprima el Indice de Masa Corporal IMC.
Repetir el proceso tantas veses como sea necesario.
Al final imprimir el promedio de todos los IMC calculados,
así como el conjunto de todas las IMC en orden aleatorio.

Considere:

1.- imc=peso(kg)/(altura(m)*altura(m))

Restricciones:
1.- Con estructura de control.
2.- Con una función que implemente parámetros y regrese valor.
3.- Implementar un conjunto.
'''


###################################
indices = []


def calcular(peso, altura):
    imc = peso/(altura*altura)
    return imc


bandera = "S"
while bandera == "S":
    pes = float(input("Ingrese su peso: "))
    alt = float(input("Ingrese su altura: "))
    imc = calcular(pes, alt)
    print(f"El IMC es igual a: {imc}")
    bandera = input("Desea continuar? (S/N): ").upper().strip()
    indices.append(imc)
print("Los indices que se ingresaron fueron: ")
print(indices)

####################################


def calcular(peso, altura):
    imc = peso/(altura*altura)
    return imc


indices = []
veces = 0
acum = 0
bandera = "S"
while bandera == "S":
    pes = float(input("Ingrese su peso en kilos: ").strip())
    alt = float(input("Ingrese su altura en metros: ").strip())
    imc = calcular(pes, alt)
    indices.append(imc)
    print(f"El IMC es: {imc:.2f}")
    bandera = input("Desea continuar? (S/N): ").upper().strip()
    veces += 1
    acum += imc
prom = acum/veces

print(f"El promedio de los IMC es: {acum:.2f}")
indices = set(indices)
print(indices)
