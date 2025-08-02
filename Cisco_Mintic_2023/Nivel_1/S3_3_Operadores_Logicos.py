# El operador and
counter = 120
value = 11
if counter > 0 and value == 100:
    print("Soy and")

# El operador or
if counter > 0 or value == 100:
    print("Soy or")

if counter is not 0:
    print("Soy not")

# Ejemplo 1:
# print(var > 0)
# print(not (var <= 0))
#
#
# # Ejemplo 2:
# print(var != 0)
# print(not (var == 0))

# La negación de una conjunción es la separación de las negaciones.
# La negación de una disyunción es la conjunción de las negaciones.
# not (p and q) == (not p) or (not q)
# not (p or q) == (not p) and (not q)

var = 17
var_right = var >> 1
var_left = var << 2
print(var, var_left, var_right)