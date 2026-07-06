def borrarPantalla():
    print("\033c")


def espereTecla():
    input("\n\t...Oprima cualquier tecla para continuar!...")


def opcionInvalida():
    input("\n\t...Opcion invalida, por favor verifique!...")


def accionExitosa():
    input("\n\t...Accion Realizada con exito!...")


def terminarSistema():
    input("\n\t\t...:::: GRACIAS POR UTILIZAR NUESTRO SISTEMA ::::...")


def menuPrincipal():
    print("\n\t\t...:::: M E N U  P R I N C I P A L ::::...")
    opcion = input(
        "\n\t1.- Agregar,\n\t2.- Borrar, \n\t3.- Modificar, \n\t4.- Mostrar, \n\t5.- Buscar, \n\t6.- Limpiar, \n\t7.- Salir\n\tEscribe una opcion: ")
    return opcion


def limpiarPeliculas(pelis):
    if len(pelis) > 0:
        pelis = pelis.clear()
        accionExitosa
    else:
        input("...No hay peliculas qué borrar!...")


def agregarPeliculas(pelis):
    print("\n\t\t...:::: AGREGAR PELICULAS ::::...")
    peli = input("Introduce el nombre de la pelicula: ").upper().strip()
    pelis.append(peli)
    accionExitosa()
    return pelis


def mostrarPeliculas(pelis):
    print("\n\t\t...:::: MOSTRAR PELICULAS ::::...")
    print("\tCodigo\t\tPelicula\n")
    for i in range(0, len(pelis)):
        print(f"{i}\t\t{pelis[i]}")
    espereTecla()


def buscarPeliculas(pelis):
    print("\n\t\t...:::: BUSCAR PELICULAS ::::...")
    peli = input("Escribir el nombre de la pelicula: ").upper().strip()
    if peli in pelis:
        print("\tCodigo\t\tPelicula\n")
        for i in range(0, len(pelis)):
            if pelis[i] == peli:
                print(f"{i}\t\t{pelis[i]}")
        espereTecla()
    else:
        input("...No existe la pelicula que estas buscando, verifique...")


def borrarPeliculas(pelis):
    posiciones = []
    print("\n\t\t...:::: BORRAR PELICULAS ::::...")
    peli = input("Escribir el nombre de la pelicula: ").upper().strip()
    if peli in pelis:
        print("\tCodigo\t\tPelicula\n")
    for i in range(0, len(pelis)):
        if pelis[i] == peli:
            posiciones.append(peli)
    if len(posiciones) > 0:
        for i in range(0, len(posiciones)):
            pelis.remove(peli)
        accionExitosa()
    else:
        input("...No existe la pelicula que estas buscando, verifique...")


def modificarPeliculas(pelis):
    print("\n\t\t...:::: MODIFICAR PELICULAS ::::...")
    peli = input(
        "Escribir el nombre de la pelicula a modificar: ").upper().strip()
    modi = input("Escribir el nombre nuevo de la pelicula: ").upper().strip()
    if peli in pelis:
        print("\tCodigo\t\tPelicula\n")
    for i in range(0, len(pelis)):
        if peli == pelis[i]:
            pelis[i] = modi
            accionExitosa()
        else:
            print("...La pelicula no se encontró:")
