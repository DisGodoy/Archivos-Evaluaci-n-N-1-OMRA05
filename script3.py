rango=int(input("Introduzca el número de VLAN: "))

if rango >= 1 and rango <= 1005:
    print("Esta es una VLAN de rango estándar")
elif rango >= 1006 and rango <= 4094:
    print("Esta es una VLAN de rango extendido")
else:
    print("Este no es un valor válido")