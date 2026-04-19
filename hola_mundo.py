# 1. Imprime "Hola, mundo"
print("Hola Mundo")

# 2. Imprime "Hola, Valeria" con el nombre en una variable
nombre = "Valeria"
print("Hola,", nombre)  # con una coma
print("Hola " + nombre)  # con un signo +

# 3. Imprimir "Hola 156!" con el número en una variable
numero = 156
print("Hola",numero) # con una coma
print (f"Hola {numero}") # con un +
print ("Hola " + str(numero)) # con un + (otra forma)

# 4. Imprimir "Me encanta comer tacos y arepas" con las comidas en variables
comida1 = "tacos"
comida2 = "arepas"
print("me encanta comer ",comida1,"y",comida2) # con ,
print("me encanta comer {} y {}".format(comida1,comida2)) # con .format()
print(f"me encanta comer {comida1} y {comida2}") # con una cadena f