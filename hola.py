nombre = input("¿Cuál es tu nombre? ")
edad_texto = input("¿Cuál es tu edad? ")
ciudad = input("¿De qué ciudad eres? ")

#Convertir edad de texto a numero
edad_texto = int(edad_texto)

#Calcular ano de nacimiento 
anio_actual = 2026
anio_nacimiento = anio_actual - edad_texto

print(f"Hola {nombre}. Tienes {edad_texto} anos y eres de {ciudad}.")
print(f"Nacistes aproximadamente en el ano {anio_nacimiento}.")
print("Nunca es tarde para encender la estufa.")