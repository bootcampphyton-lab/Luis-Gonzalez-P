#Contador dinámico: establece tres variables: 
# numInicial, numFinal y multiplo. 
# Comenzando en numInicial y pasando por numFinal,
#  imprime los números enteros que sean múltiplos de multiplo.
#  Por ejemplo: si numInicial = 3, numFinal = 10, y multiplo = 2, 
# el bucle debería de imprimir 4, 6, 8, 10 (en líneas sucesivas).
# ESTE EJERCICIO NO LOGRE DESARROLLARLO.ELCODIGO ES DE CHATGPT

# Definir variables
numInicial = 20
numFinal = 100
multiplo = 6

# Recorrer desde numInicial hasta numFinal (incluido)

for i in range(numInicial, numFinal + 1):
    if i % multiplo == 0:
        print(i)