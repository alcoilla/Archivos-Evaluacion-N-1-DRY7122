n = int(input("Ingrese número de ACL: "))

if n >= 1 and n <= 99:
    print("ACL Estandar")
elif n >= 100 and n <= 199:
    print("ACL Extendida")
elif n >= 1300 and n <= 1399:
    print("ACL Estandar")
elif n >= 2000 and n <= 2699:
    print("ACL Extendida")
else:
    print("El número no corresponde a una ACL")
