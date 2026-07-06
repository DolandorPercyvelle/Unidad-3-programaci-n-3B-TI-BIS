pi = 3.14
valor = 0
restotal = 0


def calcrectangulo(base, altura):
    return base * altura


def calcperrectangulo(base, altura):
    return 2 * (base + altura)


def calcarcirculo(radio):
    return pi * radio ** 2


def calcloncircunferencia(radio):
    return 2 * pi * radio


def calctrapecio(base1, base2, altura):
    return ((base1 + base2) * altura) / 2


def calcvolcubo(lado):
    return lado ** 3


def calcvolcilindro(radio, altura):
    return pi * radio ** 2 * altura


def calcconvgrados(celsius):
    return (9/5) * celsius + 32


def calcsalario(horas, pago):
    return horas * pago


def calcdescuento(precio, descuento):
    return precio - (precio * descuento)


def calcimc(peso, altura):
    return peso / (altura ** 2)


def calcgasolina(kilometros, litros):
    return kilometros / litros


def calcprocalificaciones(c1, c2, c3):
    return (c1 + c2 + c3) / 3


def calcpagoel(kwh, tarifa):
    return kwh * tarifa


def calcinteres(p, r, t):
    return p * r * t


resultados = []

opc = ""

while opc != "16":

    print("\n...:::MENÚ:::...")
    print("1. Área de rectángulo")
    print("2. Perímetro de rectángulo")
    print("3. Área de círculo")
    print("4. Longitud de circunferencia")
    print("5. Área de trapecio")
    print("6. Volumen de cubo")
    print("7. Volumen de cilindro")
    print("8. Convertir Celsius a Fahrenheit")
    print("9. Salario semanal")
    print("10. Calcular descuento")
    print("11. Calcular IMC")
    print("12. Rendimiento de gasolina")
    print("13. Promedio de calificaciones")
    print("14. Pago de luz")
    print("15. Interés simple")
    print("16. Salir")

    opc = input("Escribe una opcion: ")

    if opc == "1":
        base = float(input("Base: "))
        altura = float(input("Altura: "))
        resultado = calcrectangulo(base, altura)

    elif opc == "2":
        base = float(input("Base: "))
        altura = float(input("Altura: "))
        resultado = calcperrectangulo(base, altura)

    elif opc == "3":
        radio = float(input("Radio: "))
        resultado = calcarcirculo(radio)

    elif opc == "4":
        radio = float(input("Radio: "))
        resultado = calcloncircunferencia(radio)

    elif opc == "5":
        base1 = float(input("Base mayor: "))
        base2 = float(input("Base menor: "))
        altura = float(input("Altura: "))
        resultado = calctrapecio(base1, base2, altura)

    elif opc == "6":
        lado = float(input("Lado: "))
        resultado = calcvolcubo(lado)

    elif opc == "7":
        radio = float(input("Radio: "))
        altura = float(input("Altura: "))
        resultado = calcvolcilindro(radio, altura)

    elif opc == "8":
        celsius = float(input("Grados Celsius: "))
        resultado = calcconvgrados(celsius)

    elif opc == "9":
        horas = float(input("Horas trabajadas: "))
        pago = float(input("Pago por hora: "))
        resultado = calcsalario(horas, pago)

    elif opc == "10":
        precio = float(input("Precio: "))
        descuento = float(input("Descuento (ej. 0.20): "))
        resultado = calcdescuento(precio, descuento)

    elif opc == "11":
        peso = float(input("Peso (kg): "))
        altura = float(input("Altura (m): "))
        resultado = calcimc(peso, altura)

    elif opc == "12":
        kilometros = float(input("Kilómetros recorridos: "))
        litros = float(input("Litros consumidos: "))
        resultado = calcgasolina(kilometros, litros)

    elif opc == "13":
        c1 = float(input("Calificación 1: "))
        c2 = float(input("Calificación 2: "))
        c3 = float(input("Calificación 3: "))
        resultado = calcprocalificaciones(c1, c2, c3)

    elif opc == "14":
        kwh = float(input("kWh consumidos: "))
        tarifa = float(input("Tarifa por kWh: "))
        resultado = calcpagoel(kwh, tarifa)

    elif opc == "15":
        p = float(input("Capital: "))
        r = float(input("Tasa de interés: "))
        t = float(input("Tiempo: "))
        resultado = calcinteres(p, r, t)

    elif opc == "16":
        print("\n\t...:::Gracias por usar el programa!:::...")

    else:
        print("Opción inválida")
        continue

    resultados.append(resultado)
    valor += 1
    restotal += resultado
    print("Resultado: ", resultado)
print(f"\nEl promedio es: {restotal/valor}")
print("\nResultados guardados:")
resultados = tuple(resultados)
print(resultados)1
