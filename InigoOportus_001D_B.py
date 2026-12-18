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

def validacion_titulo(titulo):
    return len(titulo.strip())>0

def validacion_artista(artista):
    return len(artista.strip())>0

def validacion_genero(genero):
    return len(genero.strip())>0

def validacion_sello(sello):
    return len(sello.strip())>0

def validacion_lanzamiento(año_lanzamiento_str):
    try:
        año_lanzamiento=int(año_lanzamiento_str)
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

def precio(precio_str):
    try:
        precio=int(precio_str)
        return precio>0
    except ValueError:
        print("Ingrese un numero entero mayor a cero")

def copias(copias_str):
    try:
        copias=int(copias_str)
        return copias>=0
    except ValueError:
        print("Ingrese un numero entero mayor o igual a cero")

def leer_opcion():
    while True:
        opcion=int(input("Ingrese el numero de la opcion a realizar 1-6"))
        try:
            if 0<opcion>7:
                return opcion
            elif 0>opcion or opcion>7:
                print("Ingrese un numero entero entre 1 y 6")
        except ValueError:
            print("Ingrese un numero entero entre 1 y 6")

def main():
    while True:
        print("AAAAAAAAAA")        print("")