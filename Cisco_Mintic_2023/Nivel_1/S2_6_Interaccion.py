# La función input()
print("Dime lo que sea...")
anything = input()
print("Hmm...", anything, "... ¿en serio?")

# La función input() con un argumento
anything = input("Dime lo que sea...")
print("Hmm...", anything, "...¿en serio?")

# El resultado de la función input()
anything = input("Ingresa un número:")
something = anything ** 2.0
print(anything, "al cuadrado es", something)

# La función input() - operaciones prohibidas
anything = input("Ingresa un número: ")
something = anything ** 2.0
print(anything, "al cuadrado es", something)

# Conversión de tipos (conversiones de tipos)
anything = float(input("Ingresa un número: "))
something = anything ** 2.0
print(anything, "a la potencia de 2 es", something)

# Más sobre input() y conversión de tipo
leg_a = float(input("Ingresa la longitud del primer cateto: "))
leg_b = float(input("Ingresa la longitud del segundo cateto: "))
hypo = (leg_a**2 + leg_b**2) ** .5
print("La longitud de la hipotenusa es:", hypo)
print("La longitud de la hipotenusa es:", (leg_a**2 + leg_b**2) ** .5)

# Operadores cadena
fnam = input("¿Me puedes dar tu nombre por favor? ")
lnam = input("¿Me puedes dar tu apellido por favor? ")
print("Gracias. ")
print("\nTu nombre es " + fnam + " " + lnam + ".")

# Replicación
print("+" + 10 * "-" + "+")
print(("|" + " " * 10 + "|\n") * 5, end="")
print("+" + 10 * "-" + "+")

# Conversiones de tipos una vez más
txt_num = str(234)
leg_a = float(input("Ingresa la longitud del primer cateto: "))
leg_b = float(input("Ingresa la longitud del segundo cateto: "))
print("La longitud de la hipotenusa es " + str((leg_a**2 + leg_b**2) ** .5))