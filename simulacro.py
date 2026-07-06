
areas = []

pi = 3.14
area = 0


def calcular(radio):
    area = pi*radio*radio
    return area


valor = 0
sumas = 0
bandera = "S"
while bandera == "S":
    rad = float(input("Ingrese el radio de su circulo: ").strip())
    ar = calcular(rad)
    print(f"El area del circulo es igual a: {ar}")
    valor += 1
    sumas += ar
    areas.append(ar)
    bandera = input("Continuar? (S/N): ").upper().strip()

prom = sumas/valor

print("Las areas ingresadas fueron: ")
areas.sort()
areas.reverse()
areas = tuple(areas)
print(areas)
print("El promedio es igual a: ")
print(prom)
