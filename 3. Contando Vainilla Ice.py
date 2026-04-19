#Contando Vanilla Ice: imprime los números enteros del 1 al 100. 
# Si es divisible por 5 imprime “ice ice” en vez del número. 
# Si es divisible por 10, imprime “baby”

for i in range(1, 100):
    if i % 10 == 0:
        print("Baby")
    elif i % 5 == 0:
        print("Ice Ice")
    else:
        print(i)