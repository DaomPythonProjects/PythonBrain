fichero = open('ejemplo.txt')
print(fichero.read())

fichero = open('ejemplo.txt')
print(fichero.readline())
print(fichero.readline())

fichero = open('ejemplo.txt')
caracter = fichero.readline(1)
while caracter != "":
    #print(caracter)
    caracter = fichero.readline(1)

fichero = open('ejemplo.txt')
lineas = fichero.readlines()
print(lineas)

fichero = open('ejemplo.txt')
lineas = fichero.readlines()
for linea in lineas:
    print(linea)

# ‘r’: Por defecto, para leer el fichero.
# ‘w’: Para escribir en el fichero.
# ‘x’: Para la creación, fallando si ya existe.
# ‘a’: Para añadir contenido a un fichero existente.
# ‘b’: Para abrir en modo binario.
fichero = open('ejemplo.txt', 'r')

# Usar la variable fichero
# Cerrar el fichero
fichero.close()

fichero = open('ejemplo.txt')
try:
    # Usar el fichero
    pass
finally:
    # Esta sección es siempre ejecutada
    fichero.close()

with open('ejemplo.txt') as fichero:
    # Usar el fichero. Se cerrará automáticamente
    pass