import array

# Crear Array
int_array = array.array('i', [1, 2, 3, 4])
float_array = array.array('f', [0.0, 0.25, 0.5, 0.75, 1.0])

# Acceder a un array
print(int_array[0])  # Imprime el primer elemento (1)

# Modificar Array
int_array[2] = 10  # Cambia el tercer elemento a 10

# Insertar y agregar elementos:
int_array.insert(0, -1)  # Inserta -1 al principio
int_array.append(-3)  # Agrega -3 al final

# Eliminar elementos:
int_array.remove(2)  # Elimina el elemento con valor 2

# Imprimir el array completo:
print(int_array)

# Calcular estadísticas
print(sum(int_array))  # Suma de todos los elementos

# Ordenar el array
int_array.sort()  # Ordena los elementos en orden ascendente

# Crear matrices multidimensionales:
matrix = [array.array('i', [1, 2]), array.array('i', [3, 4])]
