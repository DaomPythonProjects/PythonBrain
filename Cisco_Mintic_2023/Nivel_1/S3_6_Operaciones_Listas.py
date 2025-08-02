#  La vida al interior de las listas
list_1 = [1]
list_2 = list_1
list_1[0] = 2
print(list_2)

# Copiando la lista completa con rebanadas.
list_1 = [1]
list_2 = list_1[:]  # Rebanada my_list[inicio:fin]
list_1[0] = 2
print(list_2)

# Copiando parte de la lista.
my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:3]
print(new_list)

# Rebanadas – índices negativos
my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:-1]
print(new_list)  # [8, 6, 4]

sample_list = ["A", "B", "C", "D", "E"]
new_list = sample_list[2:-1]
print(new_list)  # output: ['C', 'D']

my_list = [10, 8, 6, 4, 2]
new_list = my_list[-1:1]
print(new_list)  # []

my_list = [10, 8, 6, 4, 2]
new_list = my_list[:3]
print(new_list)  # [10, 8, 6]

my_list = [10, 8, 6, 4, 2]
new_list = my_list[3:]  # my_list[3:len(my_list)]
print(new_list)  # [4, 2]

# Más sobre la instrucción del
my_list = [10, 8, 6, 4, 2]
del my_list[1:3]
print(my_list)  # [10, 4, 2]

my_list = [10, 8, 6, 4, 2]
del my_list[:]
print(my_list)  # []


my_list = [10, 8, 6, 4, 2]
# del my_list # del eliminará la lista, no su contenido.
# print(my_list) # Error

# Los operadores in y not in
my_list = [0, 3, 12, 8, 2]

print(5 in my_list)
print(5 not in my_list)
print(12 in my_list)

# Listas - algunos programas simples
my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]

for i in range(1, len(my_list)):
    if my_list[i] > largest:
        largest = my_list[i]

print(largest)

my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]

for i in my_list:
    if i > largest:
        largest = i

print(largest)

my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]

for i in my_list[1:]:
    if i > largest:
        largest = i

print(largest)

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
to_find = 5
found = False

for i in range(len(my_list)):
    found = my_list[i] == to_find
    if found:
        break

if found:
    print("Elemento encontrado en el índice", i)
else:
    print("ausente")

drawn = [5, 11, 9, 42, 3, 49]
bets = [3, 7, 11, 42, 34, 49]
hits = 0

for number in bets:
    if number in drawn:
        hits += 1

print(hits)

