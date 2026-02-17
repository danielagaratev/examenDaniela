from resueltos.ejercicio_1 import ejercicio_1 
from resueltos.ejercicio_2 import ejercicio_2
from ejercicios.ejercicio_3 import ejercicio_3 

def menuPrincipal(): 
    while True: 
        print(":: Menú Principal :: ")
        print("1.- Ejercicio 1 ")
        print("2.- Ejercicio 2 ")
        print("3.- Ejercicio 3 ")
        print("4.- Salir del Programa ") 
        op= int(input("Elija la opción deseada: "))
        match(op): 
            case 1: 
                ejercicio_1()
            case 2: 
                ejercicio_2()
            case 3: 
                ejercicio_3()
            case 4: 
                break 