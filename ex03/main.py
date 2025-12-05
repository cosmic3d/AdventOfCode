# #!/usr/bin/env python
ROLL = "@"

def accessible_roll(t: tuple, map: str):
    x = t[0]
    y = t[1]
    if (map[y][x] != ROLL):
        return 0
    max_len_x = len(map[0]) - 1
    max_len_y = len(map) - 1
    roll_count = 0
    if (y > 0 and x > 0 and map[y-1][x-1] == ROLL):
        roll_count += 1
    if (y > 0 and map[y-1][x] == ROLL):
        roll_count += 1
    if (y > 0 and x < max_len_x and map[y-1][x+1] == ROLL):
        roll_count += 1
    if (x > 0 and map[y][x-1] == ROLL):
        roll_count += 1
    if (x < max_len_x and map[y][x+1] == ROLL):
        roll_count += 1
    if (y < max_len_y and x > 0 and map[y+1][x-1] == ROLL):
        roll_count += 1
    if (y < max_len_y and map[y+1][x] == ROLL):
        roll_count += 1
    if (y < max_len_y and x < max_len_x and map[y+1][x+1] == ROLL):
        roll_count += 1
    if (roll_count < 4):
        return 1
    return 0

def main():
    try:
        # Usamos sys.stdin si no especificamos un archivo, buena práctica
        # para manejar entradas más flexibles en un entorno de puzzle.
        input_file = "input.txt" # Ajusta la ruta a tu archivo si es necesario
        
        with open(input_file , 'r') as f:
            lines = [l.strip() for l in f.readlines()]
    
        mapa = [list(x) for x in lines]
        removable_rolls = []
        result = -1
        final_removed_rolls = 0
        while (result != 0):
            result = 0
            for i in range(len(mapa)):
                for j in range(len(mapa[0])):
                    if (accessible_roll((j, i), mapa) == 1):
                        result += 1
                        removable_rolls.append((i, j))
            print(f'Removing {result} rolls...')
            for roll in removable_rolls:
                mapa[roll[0]][roll[1]] = "."
            final_removed_rolls += result
            removable_rolls.clear()
            
        print("\n--- Resultado Final ---")
        print(f"La suma de rolls válidos es: {final_removed_rolls}")

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo de entrada '{input_file}'.")
    except ValueError as e:
        print(f"Error de valor durante la conversión: {e}")
        # Maneja casos donde el número es demasiado grande para los tipos estándar si fuera necesario,
        # pero para este puzzle, un tipo entero grande de Python (arbitrary-precision integer) es suficiente.

if __name__ == "__main__":
    # La configuración del límite de recursión no es necesaria para este código
    # porque usamos bucles iterativos en lugar de recursión.
    main()