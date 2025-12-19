#Cree un programa CLI de consulta de datos atómicos. 
# Mostrará la tabla periódica y preguntará al usuario por un número atómico o símbolo de un elemento. 
# Los datos atómicos se encuentran en un csv que el programa debe leer usando únicamente la librería estándar de python 
# (no se puede usar librerías externas com numpy o pandas). 
# La siguiente imagen muestra un ejemplo de la salida del programa esperada.
import csv
import os
import sys
print("TABLA PERIODICA ESPAÑOLA DE LOS ELEMENTOs DE LA TIERRA")
print("Hecho por M.C.G")

def mostraTabla():
    # 1. Diccionario principal
    elementos = {
        (1, 1): "H", (1, 18): "He",
        (2, 1): "Li", (2, 2): "Be", (2, 13): "B", (2, 14): "C", (2, 15): "N", (2, 16): "O", (2, 17): "F", (2, 18): "Ne",
        (3, 1): "Na", (3, 2): "Mg", (3, 13): "Al", (3, 14): "Si", (3, 15): "P", (3, 16): "S", (3, 17): "Cl", (3, 18): "Ar",
        (4, 1): "K", (4, 2): "Ca", (4, 3): "Sc", (4, 4): "Ti", (4, 5): "V", (4, 6): "Cr", (4, 7): "Mn", (4, 8): "Fe", (4, 9): "Co", (4, 10): "Ni", (4, 11): "Cu", (4, 12): "Zn", (4, 13): "Ga", (4, 14): "Ge", (4, 15): "As", (4, 16): "Se", (4, 17): "Br", (4, 18): "Kr",
        (5, 1): "Rb", (5, 2): "Sr", (5, 3): "Y", (5, 4): "Zr", (5, 5): "Nb", (5, 6): "Mo", (5, 7): "Tc", (5, 8): "Ru", (5, 9): "Rh", (5, 10): "Pd", (5, 11): "Ag", (5, 12): "Cd", (5, 13): "In", (5, 14): "Sn", (5, 15): "Sb", (5, 16): "Te", (5, 17): "I", (5, 18): "Xe",
        (6, 1): "Cs", (6, 2): "Ba", (6, 3): "La", (6, 4): "Hf", (6, 5): "Ta", (6, 6): "W", (6, 7): "Re", (6, 8): "Os", (6, 9): "Ir", (6, 10): "Pt", (6, 11): "Au", (6, 12): "Hg", (6, 13): "Tl", (6, 14): "Pb", (6, 15): "Bi", (6, 16): "Po", (6, 17): "At", (6, 18): "Rn",
        (7, 1): "Fr", (7, 2): "Ra", (7, 3): "Ac", (7, 4): "Rf", (7, 5): "Db", (7, 6): "Sg", (7, 7): "Bh", (7, 8): "Hs", (7, 9): "Mt", (7, 10): "Ds", (7, 11): "Rg", (7, 12): "Cn", (7, 13): "Nh", (7, 14): "Fl", (7, 15): "Mc", (7, 16): "Lv", (7, 17): "Ts", (7, 18): "Og",
    }

    # 2.  filas inferiores (Lantinidos y actinidos)
    lantanidos = ["Ce", "Pr", "Nd", "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb", "Lu"]
    actinidos   = ["Th", "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm", "Md", "No", "Lr"]

    print("\n" + " " * 20 + "Periodic Table of Elements\n")

    # Cabecera de columnas 1-18
    header = "    "
    for col in range(1, 19):
        header += f"{col:<4}"
    print(header)

    # Filas principales
    for row in range(1, 8):
        linea = f"{row:<4}"
        for col in range(1, 19):
            simbolo = elementos.get((row, col), "")
            linea += f"{simbolo:<4}"
        print(linea)

    print("\n")

    # Margen para centrar el bloque inferior (alineado aprox con Sc/Ti)
    margen_f = " " * 12 

    # Lantánidos
    fila_lan = margen_f
    for elem in lantanidos:
        fila_lan += f"{elem:<4}"
    print(fila_lan)

    # Actínidos
    fila_act = margen_f
    for elem in actinidos:
        fila_act += f"{elem:<4}"
    print(fila_act)

def cargarDatos():
    elementos = {}
    with open('periodictable.csv', mode='r', encoding='utf-8-sig') as csvfile:
        lector = csv.reader(csvfile)
        for fila in lector:
            if not fila or len(fila) < 4:
                continue
            numero = fila[0].strip()
            simbolo = fila[1].strip()
            nombre = fila[2].strip()
            origen = fila[3].strip()
            elementos[numero] = {
                "Número atómico": numero,
                "Símbolo": simbolo,
                "Nombre": nombre,
                "Origen del nombre": origen,
                "Grupo": fila[4].strip(),
                "Período": fila[5].strip(),
                "Masa atómica": fila[6].strip(),
                "Densidad": fila[7].strip(),
                "Punto de fusión": fila[8].strip(),
                "Punto de ebullición": fila[9].strip(),
                "Capacidad calorífica": fila[10].strip(),
                "Electronegatividad": fila[11].strip(),
                "Abundancia": fila[12].strip()
            }
    return elementos



def search(dicElem):
    print("¿ SOBRE QUÉ ELEMENTO DESEA BUSCAR INFORMACION?\n")
    print("Para buscar informacion sobre un elemento puede buscar sobre el numero atomico(Z) o el nombre del elemento")
    print("*nota: para buscar mediante el nombre debe ser inglés y la primera MAYUSCULA*")
    busqueda = input("Ingrese:").strip()
    
    if busqueda.isdigit(): 
        return dicElem.get(busqueda) 
    else: busqueda = busqueda.capitalize() 
    for datos in dicElem.values(): 
        if datos["Símbolo"] == busqueda: 
            return datos 
    
    return None # Si no encuentra nada


def showElInfo(element):    
    print("\n" + "═" * 40)
    print(f" RESULTADOS PARA: {element.get('Element', 'Desconocido').upper()}")
    print("═" * 40)
    
    for clave, valor in element.items(): 
        print(f" {clave:25}: {valor}")
    print("═" * 40)

def main():
    datos= cargarDatos()
    
    while True:
        mostraTabla()
        result = search(datos)
        
        if result:
            showElInfo(result)
            
        else:
            print(f"\n[!] No se encontró el elemento . Inténtalo de nuevo.")
        
        input("\nPresiona Enter para realizar otra consulta...")
        
        

# print(main())
#print(cargarDatos())
main()