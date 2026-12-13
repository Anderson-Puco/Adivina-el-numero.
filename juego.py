import random
#Juego: Adivina el numero
#La computadora piensa un numero y el jugador lo adivina
#Generar un numero secreto entre 1 y 100
numero_secreto = random.randint(1,100)

#Contador de intentos
intentos = 0

print("ADIVINA EL NUMERO")

print("Pense un numero del 1 al 100.Adivinalo")

#Bucle: Se repite hasta que el jugador lo adivine
while True:
    try:
        numero_del_jugador =int(input("\ningresa tu numero:"))
        intentos += 1

        #Condicionales: Comparamos el numero ingrasado
        if numero_del_jugador == numero_secreto:
            print("\n¡FELICIDADES! Adivinaste.")
            print("El numero secreto era:",numero_secreto)
            print("Intentos realizados:",intentos)
            break
        
        elif numero_del_jugador < numero_secreto:
            print("El numero secreto es MAYOR, intenta de nuevo.")

        else:
            print("El numero secreto es MENOR, intenta de nuevo.")
            
    except ValueError:
            
            print("Error: Ingresa solamente numeros enteros.")

print("FIN DEL JUEGO")
