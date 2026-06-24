# practica 2 - caja fuerte
# crear un programa que simule una caja fuerte electronica
# consignas
# la lcave correcta sera 9876
# el usuario tendra 3 intentos para ingresar la clave
# si la clave es correcta debe mostrar: "caja fuerte abierta"
# si la clave es incorrecta debe mostrar: "clave incorrecta"
# si el usuario realiza 3 intentos incorrectos debera mostrarse "caja fuerte bloqueada"
#requisitos:
# la clave correcta debe guardarse en una variable tipo INT
# el valor ingresado debe convertirse utilizando INT()
# utilizar un bucle para repetir los intentos
# utilizar una estructura IF/ ELSE
#-------------------------------------------------------------------------------------

correct_password = 9876
attemps = 0
max_attemps = 3
password = int(input("ingresar clave de 4 digitos: "))
while attemps < max_attemps:
    if password == correct_password:
        print ("ACCESO CONCEDIDO. Abriendo caja fuerte...")
        break
    else:
        attemps += 1
        if attemps < max_attemps:
            print (f"CLAVE INCORRECTA. quedan {max_attemps - attemps} intento/s.")
            password = int(input("ingresar clave de 4 digitos: "))
        else :
            print ("Se ha quedado sin intentos. Su caja fuerte a sido bloqueada")