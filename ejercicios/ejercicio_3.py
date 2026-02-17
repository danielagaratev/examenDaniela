import math 

def leerDatos(): 
  cm= float(input("Esciba una distancia en centímetros: "))
  return cm 

def calcularDatos(cm):
  m= cm / 100
  km= m / 1000 
  return m, km 

def mostrarRes(cm, m, km): 
  if cm > 0: 
    print("Distancia en centímetros: ", cm, "cm")
    print("Distancia en metros: ", m, "m")
    print("Distancia en kilómetros: ", km, "km")
  else: 
    print("Escriba una distancia mayor a 0") 
   

def ejercicio_3(): 
  cm= leerDatos()
  m, km= calcularDatos(cm)
  mostrarRes(cm, m, km)

ejercicio_3()