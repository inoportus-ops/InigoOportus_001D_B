def validar_codigo(codigo):
    return len(codigo.strip())>0

def validar_titulo(titulo):
    return len(titulo.strip())>0

def validar_artista(artista):
    return len(artista.strip())>0

def validar_genero(genero):
    return len(genero.strip())>0

def validar_sello(sello):
    return len(sello.strip())>0

def validar_lanzamiento(año_lanzamiento_int):
    try:
        año_lanzamiento=int(año_lanzamiento_int)
        return año_lanzamiento>0
    except ValueError:
        print("Ingrese el año en el que salio el album")

def validar_nacional(es_nacional):
    while True:
        es_nacional=input("¿El album es nacional? (s/n)")
        try:
            if es_nacional=="s":
                return True
            elif es_nacional=="n":
                return False
            else:
                print("Ingrese 's' para nacional y 'n' para internacional")
        except ValueError:
            print("Ingrese 's' para nacional y 'n' para internacional")

def validar_precio(precio_int):
    try:
        precio=int(precio_int)
        return precio>0
    except ValueError:
        print("Ingrese un numero entero mayor a cero")

def validar_copias(copias_int):
    try:
        copias=int(copias_int)
        return copias>=0
    except ValueError:
        print("Ingrese un numero entero mayor o igual a cero")

def copias_genero(albumes, catalogo, genero):
    for albumes in range (len(albumes)):
        print

def buscar_precios(p_min, p_max, catalogo, albumes):
    for catalogos in range (len(albumes)):
        print

def buscar_codigo(albumes, codigo):
    for albumes in range (len(albumes)):
        print
    
def actualizar_precio(codigo, nuevo_precio, albumes):
    for albumes in range(len(albumes)):
        print

def leer_opcion():
    while True:
        try:
            opcion=int(input("Ingrese el numero de la opcion a realizar 1-6: "))
            if 1<=opcion<=6:
                return opcion
            else:
                print("Ingrese un numero entero entre 1 y 6")
        except ValueError:
            print("Debe ingresar valores numericos")

def mostrar_menu():
    print("========= MENÚ PRINCIPAL =========")
    print("1. Copias por género")
    print("2. Búsqueda de álbumes por rango de precio")
    print("3. Actualizar precio de álbum")
    print("4. Agregar Album")
    print("5. Eliminar Album")
    print("6. Salir")
    print("==================================")

def main():
    albumes={
        'AL001': ['Tierra y Mar', 'Los porteños', 'rock', 2018, 'SonidoSur', True],
        'AL002': ['Noche Eterna', 'Dark Room', 'metal', 2020, 'NightLabel', False],
        'AL003': ['Pop Hits 2022', 'Varios', 'pop', 2022, 'GlobalBeats', False],
        'AL004': ['Alma Latina', 'C. Reyes', 'salsa', 2019, 'RitmoVivo', True],
        'AL005': ['Jazz en Casa', 'The Blue Trio', 'Jazz', 2021, 'BlueNote', False],
        'AL006': ['Electronica 5.0', 'DJ Phantom', 'electronica', 2023, 'WaveSound', False]
    }

    catalogo={
        'AL001': [9990, 8],
        'AL002': [11990, 0],
        'AL003': [7990, 15],
        'AL004': [9990, 4],
        'AL005': [13990, 2],
        'AL006': [8990, 7]
    }
    opcion=0
    while opcion!=6:
        mostrar_menu()
        opcion=leer_opcion()

        if opcion==1:
            genero=input("Ingrese el genero a consultar: ")
            copias_genero(albumes, catalogo, genero)

        elif opcion==2:
            while True:
                try:
                    p_min=int(input("Ingrese precio minimo: "))
                    p_max=int(input("Ingrese precio maximo: "))
                    if p_min < 1 or p_min>p_max:
                        print("Error el precio no puede ser menor a cero y el precio maximo debe ser mayor al precio minimo")
                    else:
                        break
                except ValueError:
                    print("Debe ingresar valores numericos")
                
            buscar_precios(p_min, p_max, catalogo, albumes)

        elif opcion==3:
            continuar="s"
            while continuar=="s":
                codigo=int(input("Ingrese el codigo del album: "))
                buscar_codigo(albumes, codigo)
                while True:
                    precio_int=input("Ingrese nuevo precio")
                    if validar_precio(precio_int):
                        nuevo_precio = int(precio_int)
                        break
                    print("El precio debe ser mayor a 0")
                if actualizar_precio(codigo, nuevo_precio, albumes):
                    print("Promedio actualizado")
                else:
                    print("No se pudo actualizar el promedio")
        
        elif opcion==4:
            codigo=input("Ingrese el codigo del album: ")
            validar_codigo(codigo)
            if validar_codigo == 0:
                print("Error el codigo no puede estar vacio")
            titulo=input("Ingrese el titulo del album: ")
            validar_titulo(titulo)
            if validar_titulo == 0:
                print("Error el titulo no puede estar vacio")
            artista=input("Ingrese el codigo del album: ")
            validar_artista(artista)
            if validar_artista == 0:
                print("Error el artista no puede estar vacio")
            genero=input("Ingrese el género del album: ")
            validar_genero(genero)
            if validar_genero == 0:
                print("Error el género no puede estar vacio")
            año_lanzamiento=int("Ingrese el año de lanzamieno")
            validar_lanzamiento(año_lanzamiento)
        
        elif opcion==5:
            continuar="s"
            while continuar=="s":
                codigo=int(input("Ingrese el codigo del album: "))
                buscar_codigo(albumes, codigo)

main()             