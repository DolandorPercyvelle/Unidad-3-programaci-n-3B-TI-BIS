import funciones
from peliculas import crud


def menuPrincial():
    print("\n\t\t...:::: M E N U  P R I N C I P A L ::::...\n")
    opcion = input(
        "\n\t1.- Agregar\n\t2.- Borrar\n\t3.- Modificar\n\t4.- Mostrar\n\t5.- Buscar\n\t6.- Limpiar\n\t7.- Salir\n\t\tEscribe un opcion: ").strip()
    return opcion


def agregarPeliculas(conexionBD):
    print("\n\t\t...:::: AGREGAR PELICULAS ::::...\n")
    peli = input("Introducir el nombre de la pelicula: ").upper().strip()
    respuesta = crud.insertar(peli, conexionBD)
    if respuesta:
        funciones.accionExitosa()
    else:
        funciones.accionNoExitosa()


def mostrarPeliculas(conexionBD):
    print("\n\t\t...:::: MOSTRAR PELICULAS ::::...\n")
    pelis = crud.consultar(conexionBD)
    if pelis != []:
        print("\tCodigo\t\tPelicula\n")
        for i in pelis:
            print(f"\t{i[0]}\t\t{i[1]}")
        funciones.espereTecla()
    else:
        print("... No hay peliculas qué mostrar, verifique!...")
        funciones.espereTecla()


def limpiarPeliculas(conexionBD):
    ban = True
    while ban:
        res = input(
            "Estás seguro que deseas borrar todas las peliculas (Sí/No)? ").upper().strip()
        if res == "SI":
            respuesta = crud.vaciar(conexionBD)
            if respuesta:
                funciones.accionExitosa()
                ban = False
            else:
                input("...¡No hay peliculas que borrar!...")
                ban = False
            funciones.espereTecla()
        elif res == "NO":
            funciones.espereTecla
            ban = False

            # def buscarPeliculas(pelis):
            #     print("\n\t\t...:::: BUSCAR PELICULAS ::::...\n")
            #     peli=input("Escribir el nombre de la pelicula: ").upper().strip()
            #     if peli in pelis:
            #         print("\tCodigo\t\tPelicula\n")
            #         for i in range(0,len(pelis)):
            #           if peli==pelis[i]:
            #              print(f"{i+1}\t\t{pelis[i]}")
            #         funciones.espereTecla()
            #     else:
            #         input("...¡No exite la pelicula que estas buscando, verifique!...")

            # def borrarPeliculas(pelis):
            #     posiciones=[]
            #     print("\n\t\t...:::: BORRAR PELICULAS ::::...\n")
            #     peli=input("Escribir el nombre de la pelicula: ").upper().strip()
            #     if peli in pelis:
            #         for i in range(0,len(pelis)):
            #             if peli==pelis[i]:
            #                 opc=""
            #                 while opc!="si" and opc!="no":
            #                   opc=input("¿Deseas borrar la pelicula (Si/No)? ").lower().strip()
            #                 if opc=="si":
            #                   posiciones.append(i)
            #         if len(posiciones)>0:
            #             for i in range(0,len(posiciones)):
            #                 pelis.remove(peli)
            #             funciones.accionExitosa()
            #     else:
            #         input("...¡No exite la pelicula que estas buscando, verifique!...")

            # def modificarPeliculas(pelis):
            # posiciones=[]
            # print("\n\t\t...:::: MODIFICAR PELICULAS ::::...\n")
            # peli=input("Escribir el nombre de la pelicula: ").upper().strip()
            # if peli in pelis:
            #     for i in range(0,len(pelis)):
            #         if peli==pelis[i]:
            #             opc=""
            #             while opc!="si" and opc!="no":
            #               opc=input("¿Deseas modificar la pelicula (Si/No)? ").lower().strip()
            #             if opc=="si":
            #               pelis[i]=input("Escribe el nuevo nombre: ").upper().strip()
            #               funciones.accionExitosa()
            # else:
            #     input("...¡No exite la pelicula que estas buscando, verifique!...")
