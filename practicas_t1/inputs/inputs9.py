#Pedir una calificación y mostrar si es mayor o menor que 70.
Calificacion=float(input("Ingrese una calificacion(0 a 100): "))
if Calificacion<70:
    print("La calificacion ingresada es menor a 70 :c")
elif 70<Calificacion<100:
    print("La calificacion ingresada es mayor a 70 :D")
elif Calificacion>100:
    print("La calificacion ingresada es invalida >:|")
else :
   breakpoint