# value = 0
# try:
#     value = int(input('Ingresa un número natural: '))
#     print('El recíproco de', value, 'es', 1/value)
# except ValueError:
#     print('No se que hacer con', value)
# except ZeroDivisionError:
#     print('La división entre cero no está permitida en nuestro Universo.')


# La excepción predeterminada y cómo usarla
try:
    value = int(input('Ingresa un número natural: '))
    print('El recíproco de', value, 'es', 1/value)
except ValueError:
    print('No se que hacer con.')
except ZeroDivisionError:
    print('La división entre cero no está permitida en nuestro Universo.')
except:
    print('Ha sucedido algo extraño, ¡lo siento!')
