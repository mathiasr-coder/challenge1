import math # es para poner el valor infinito



print("\n--BIENVENIDO AL LABERINTO DEL GATO Y EL RATÓN!!--")

tablero = []
lista_de_tablero = [5,7,10]

print("\nSelecciona el tamaño del tablero:")
for i in range(len(lista_de_tablero)):
    print(f"{i+1} = {lista_de_tablero[i]}x{lista_de_tablero[i]}")

while True:
    try:
        opcion_tablero = int(input("Elige una opción: "))
        
        if 1 <= opcion_tablero <= len(lista_de_tablero):
            tam = lista_de_tablero[opcion_tablero - 1]
            break
        else:
            print("Opción no válida.")
    
    except ValueError:
        print("Debes ingresar un número válido.")

# CREAR TABLERO
for i in range(tam):
    fila = []
    for j in range(tam):
        fila.append(".")
    tablero.append(fila)

# POSICIONES INICIALES
pos_raton = (tam - 1, 0)        # abajo izquierda
pos_gato = (tam // 2, tam // 2) # centro
pos_escape = (0, tam - 1)       # arriba derecha


tablero[pos_raton[0]][pos_raton[1]] = "R"
tablero[pos_gato[0]][pos_gato[1]] = "G"
tablero[pos_escape[0]][pos_escape[1]] = "E"

# MOSTRAR TABLERO
for fila in tablero:
    for celda in fila:
        print(celda, end=" ")
    print()


# SELECCIONAR PERSONAJE
while True:
    try:
        select_player = int(input("\nElige un personaje "
        "\n 1 = R (Ratón) \n 2 = G (Gato) \n 3 = Salir \n Elige una opcion: "))
        if select_player == 1:
            player = "R"
            print("Haz elegido al ratón tú misión es escapar.")
            break

        elif select_player == 2:
            player = "G"
            print("Haz elegido al gato, tu misión es atrapar al "
                "ratón e impedir que se escape.")
            break
        
        elif select_player == 3:
            print("Eso es todo... ¡Hasta pronto!\n")
            break

        else:
            print("\n--Número no válido. Por favor, elige 1 o 2.--\n")
    
    except ValueError:
        print("Error: Debes ingresar un número entero!\n")




