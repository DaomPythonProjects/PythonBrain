# Listas dentro de listas
row = []
for i in range(8):
    row.append("WHITE_PAWN")

# Comprensión de lista
row = ["WHITE_PAWN" for i in range(8)]
squares = [x ** 2 for x in range(10)]
twos = [2 ** i for i in range(8)]
odds = [x for x in squares if x % 2 != 0 ]

print(f"row = {row}", f"squares = {squares}", f"twos = {twos}", f"odds = {odds}", sep="\n")

board = []
for i in range(8):
    row = ["EMPTY" for i in range(8)]
    board.append(row)

board = [["EMPTY" for fila in range(8)] for col in range(8)]
print(board)

# Naturaleza multidimensional de las listas: aplicaciones avanzadas
temps = [[0.0 for h in range(24)] for d in range(31)]
print(temps)

# Determinar la temperatura promedio mensual del mediodía.
# Suma las 31 lecturas registradas al mediodía y divida la suma por 31.
# Puedes suponer que la temperatura de medianoche se almacena primero
total = 0.0
for day in temps:
    total += day[11]
average = total / 31
print("Temperatura promedio al mediodía:", average)

# Ahora encuentra la temperatura más alta durante to_do el mes
highest = -100.0
for day in temps:
    for temp in day:
        if temp > highest:
            highest = temp
print("La temperatura más alta fue:", highest)

# Los días en que la temperatura al mediodía fue de al menos 20 ℃
hot_days = 0
for day in temps:
    if day[11] > 20.0:
        hot_days += 1
print(hot_days, "fueron los días calurosos.")

# 3 edificios, 15 pisos, 20 habitaciones.
rooms = [[[False for r in range(20)] for f in range(15)] for t in range(3)]

# reservar una habitación: en el segundo edificio, en el décimo piso, habitación 14:
rooms[1][9][13] = True

# desocupar el segundo cuarto en el quinto piso ubicado en el primer edificio
rooms[0][4][1] = False

# Verifica si hay disponibilidad en el piso 15 del tercer edificio:
vacancy = 0
for room_number in range(20):
    if not rooms[2][14][room_number]:
        vacancy += 1

print(vacancy)

