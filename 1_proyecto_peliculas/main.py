""" 
Crear un proyecto que permita gestionar (administrar) peliculas. Colocar un menu de opciones: Agregar, Borrar, Modificar, Mostrar, Buscar, Limpiar una lista de peliculas.

Notas:
1.- Utilizar funciones y mandar llamar desde otro archivo (modulo)
2.- Utilizar dict para almacenar los atributos (nombre, categoria, clasificacion, genero, idioma) de peliculas
3.- Utilizar o implementar BD relacional con MySQL para gaurdar la información

"""
import peliculas

pelis = []

opc = ""

while opc != "7":
    peliculas.borrarPantalla()
    opc = peliculas.menuPrincipal()

    if opc == "1":
        pelis = peliculas.agregarPeliculas(pelis)
    elif opc == "2":
        peliculas.borrarPeliculas(pelis)
    elif opc == "3":
        peliculas.modificarPeliculas(pelis)
    elif opc == "4":
        peliculas.mostrarPeliculas(pelis)
    elif opc == "5":
        peliculas.buscarPeliculas(pelis)
    elif opc == "6":
        peliculas.limpiarPeliculas
    elif opc == "7":
        print("\n\t...Saliendo del programa!...")
        peliculas.terminarSistema()
    else:
        peliculas.opcionInvalida()
