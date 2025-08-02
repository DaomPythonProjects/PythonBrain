# https://peps.python.org/pep-0008/
# No correctos
# 10t (no comienza con una letra)
# !important (no comienza con una letra)
# exchange rate (contiene un espacio).

# Cómo crear una variable
var = 1
print(var)

# Cómo emplear una variable
var = 1
account_balance = 1000.0
client_name = 'John Doe'
print(var, account_balance, client_name)
print(var)

var = "3.8.5"
print("Python version: " + var)

# Cómo asignar un nuevo valor a una variable ya existente
var = 1
print(var)
var = var + 1
print(var)

# Resolviendo problemas matemáticos simples
a = 3.0
b = 4.0
c = (a ** 2 + b ** 2) ** 0.5
print("c =", c)

# Operadores Abreviados
x = 1
x = x * 2
x *= 2
x += 1