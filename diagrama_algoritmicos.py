# definir el valor actual del euro y el dolar von respecto al peso mexicano
tipo_cambio_eur_a_mxn = 23.70
tipo_cambio_usd_a_mxn = 20.75

#solicitar al usuario el tipo de conversion
tipo_conversion = input("ingrese la moneda de origenpar la convesion (EUR/USD): ")

# solicitar al usuario el monto a conevrtir
monto_a_convertir = float(input("ingrese el monto a convertir: "))

#realizar la conversion utilizando el tipo de cambio, mostrar el resultado

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print ("el resultado de la conversion de EUR a MXN es:", resultado)
elif tipo_conversion.upper() == "USD":
                           resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
                           print ("el resultado de la conversion de USD a MXN es: ", resultado)
else:
    print ("no esta disponible este tipo de conversion actualmente")