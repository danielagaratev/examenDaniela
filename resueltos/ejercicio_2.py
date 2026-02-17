import math 
def leerEcuacion():
    print('ECUACIÓN A X + B = 0')
    a = float(input('Escriba el valor del coeficiente a: '))
    b = float(input('Escriba el valor del coeficiente b: '))
    return a, b
2
def mostrarResultados(a, b): 
  if a == 0 and b == 0:
        print('Todos los números son solución')
  elif a == 0:
        print('La ecuación no tiene solución')
  else:
        x = -b / a
        print(f'La ecuación tiene una solución: {x}')
  return a, b

def ejercicio_2(): 
  a, b= leerEcuacion()
  mostrarResultados(a, b)

ejercicio_2()