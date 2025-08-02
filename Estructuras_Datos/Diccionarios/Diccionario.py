import random

# mi_diccionario = {"key1":<value1>,"key2":<value2>,"key3":<value3>,"key4":<value4>}
notas_a = {'Jorge': 500, 'Diana': 600, 'Rodrigo': 800, 'Julia': 750, 'Li': 900}
print(notas_a['Rodrigo'])

clientes = ["Alex", "Bob", "Carol", "Dave", "Flow", "Katie", "Nate"]
diccionario_descuentos = {cliente: random.randint(1, 100) for cliente in clientes}
print(diccionario_descuentos)

print(diccionario_descuentos.items())

clientela_10 = {cliente: descuento for (cliente, descuento) in diccionario_descuentos.items() if descuento < 30}
print(clientela_10)

dias = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
temp = [30.5, 32.6, 31.8, 33.4, 29.8, 30.2, 29.9]
temp_semanal = {dias: temp for (dias, temp) in zip(dias, temp)}
print(temp_semanal, temp_semanal["Thursday"])

notas_b = dict(diego=5, carlos=4)
print(notas_b.keys())

print(notas_b)
