def presentarpersona(nombre="Usuario", edad=None, *aficiones):
    mensaje = nombre
    if edad != None:
        mensaje += "tiene " + str(edad) + " años"
    if len(aficiones) > 0:
        mensaje += " y le gusta " + ", ".join(aficiones)
    print (mensaje)
    
presentarpersona("Ismael ", 19, "correr", "pensar y " "jugar")
presentarpersona("Alba ", 21, "la danza")
presentarpersona()
presentarpersona("Alejandro ", 18)
