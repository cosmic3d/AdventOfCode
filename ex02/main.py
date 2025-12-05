# #!/usr/bin/env python
# # -*- coding: utf-8 -*-

# def remove_concatenated_duplicates(line: str):
#     char_tmp = line[0]
#     new_line = "" + line[0]
#     for char in line:
#         if (char == char_tmp):
#             continue
#         new_line = new_line + char
#         char_tmp = char
#     return new_line

# def find_next_biggest_joltage_idx(line, current_biggest_joltage, allowed_length, first_time):
#     if (current_biggest_joltage == 8 and line == "811111111111119"):
#         print("hemlo")
#     if (allowed_length >= len(line)): # Faltan números para llegar a 12, abortamos misión
#         return -1
#     i = 0
#     line_len = len(line)
#     # print(f'Line len is: {line_len}')
#     while (i < line_len):
#         if (int(line[i]) == current_biggest_joltage):
#             if (allowed_length + i >= len(line)):
#                 return -1
#             if (not first_time and i == 0):
#                 i += 1
#                 continue
#             return i
#         i += 1
#     return -1
# def get_largest_joltage(line: str):
#     largest_joltage = ""
#     last_joltage_idx = 0
#     first_time = True
    
#     # line = remove_concatenated_duplicates(line)
#     print(f'Line: {line}')
#     line_nums = sorted([int(x) for x in list(set(line))], reverse=True)
#     print(f'Line_nums: {line_nums}')
#     last_line_num = line_nums[0]
#     # print(largest_joltage)
#     while (len(largest_joltage) < 12):
#         result = find_next_biggest_joltage_idx(
#             line[last_joltage_idx:],
#             last_line_num,
#             12 - len(largest_joltage),
#             first_time
#         )
#         # print(result)
#         if (result == -1):
#             if (len(line_nums) == 0):
#                 line_nums = sorted([int(x) for x in list(set(line))], reverse=True)
#                 last_line_num = line_nums[0]
#                 # print("SALVESE QUIEN PUEDA esto no deberia pasar espero xd")
#                 # exit(0)
#             else:
#                 # print(f'Line_nums before: {line_nums}')
#                 line_nums.pop(0) # Vamos al siguiente número más grande
#                 if (len(line_nums) > 0):
#                     last_line_num = line_nums[0]
#                 # print(f'Line_nums after: {line_nums}')
#             continue
#         last_joltage_idx += result
#         largest_joltage = largest_joltage + line[last_joltage_idx]
#         line_nums = sorted([int(x) for x in list(set(line))], reverse=True)
#         last_line_num = line_nums[0]
#         if (first_time):
#             first_time = False
#         # print(f'Index -> {last_joltage_idx} Largest joltage -> {largest_joltage}')
#     print(f'Largest joltage: {largest_joltage}')
#     return largest_joltage

# def main():
#     result = 0
#     input_file = "C:/Users/JesúsNavarroRomero/AdventOfCode/ex02/input.txt"
#     with open(input_file , 'r') as f:
#         lines = [l.rstrip('\n') for l in f.readlines()]
#     for line in lines:
#         result += int(get_largest_joltage(line))
#     print(result)

#     return 0

# if __name__ == "__main__":
#     main()

import sys

# La longitud fija que necesitamos para el resultado
LONGITUD_RESULTADO = 12

def get_largest_joltage(line: str) -> str:
    """
    Encuentra la subcadena de 12 dígitos que forma el número más grande 
    utilizando un algoritmo Voraz con restricción de ventana.
    """
    
    longitud_entrada = len(line)
    
    # Si la línea de entrada es menor que 12, el problema no es válido, 
    # pero por seguridad, manejamos el caso o devolvemos la entrada si es igual a 12.
    if longitud_entrada < LONGITUD_RESULTADO:
        return "0" # o manejar el error apropiadamente
    if longitud_entrada == LONGITUD_RESULTADO:
        return line

    indice_inicio_busqueda = 0
    resultado = []  # Usamos una lista para construir el resultado eficientemente

    # Iteramos 12 veces (una vez para cada dígito del resultado)
    for k in range(1, LONGITUD_RESULTADO + 1):
        
        # 1. Definir el Límite de Búsqueda (la "Ventana")
        # El límite superior (exclusivo) de la búsqueda.
        # Debe haber suficientes dígitos restantes en la entrada para completar 
        # las (LONGITUD_RESULTADO - k) posiciones restantes.
        # Posición Máxima: longitud_entrada - (posiciones_faltantes)
        posiciones_faltantes = LONGITUD_RESULTADO - k
        limite_busqueda_exclusivo = longitud_entrada - posiciones_faltantes
        
        # 2. Buscar el dígito más grande en la ventana [indice_inicio_busqueda, limite_busqueda_exclusivo)
        mejor_digito_caracter = '0'
        mejor_indice = -1
        
        # Iteramos solo en el rango relevante de la subcadena
        for i in range(indice_inicio_busqueda, limite_busqueda_exclusivo):
            digito_actual = line[i]
            
            # Si encontramos un dígito más grande, lo registramos.
            if digito_actual > mejor_digito_caracter:
                mejor_digito_caracter = digito_actual
                mejor_indice = i
                
                # Optimización: Si encontramos un '9', es el mejor posible, 
                # así que lo elegimos inmediatamente.
                if mejor_digito_caracter == '9':
                    break # Salimos del bucle de búsqueda (for i...)
                    
        # 3. Actualizar el Resultado y el Punto de Inicio para la siguiente iteración
        resultado.append(mejor_digito_caracter)
        # La próxima búsqueda debe comenzar *después* del dígito que acabamos de elegir
        indice_inicio_busqueda = mejor_indice + 1
        
    return "".join(resultado)

# ----------------------------------------------------------------------
# Funciones originales no necesarias para la lógica central:
# La función remove_concatenated_duplicates no es necesaria ni correcta para este problema.
# La función find_next_biggest_joltage_idx ha sido reemplazada por la lógica principal.
# ----------------------------------------------------------------------

def main():
    try:
        # Usamos sys.stdin si no especificamos un archivo, buena práctica
        # para manejar entradas más flexibles en un entorno de puzzle.
        input_file = "input.txt" # Ajusta la ruta a tu archivo si es necesario
        
        total_joltage = 0
        with open(input_file , 'r') as f:
            lines = [l.strip() for l in f.readlines()]
            
        print("--- Proceso de Cálculo ---")
        for line in lines:
            if not line:
                continue
            
            largest_joltage_str = get_largest_joltage(line)
            joltage_value = int(largest_joltage_str)
            total_joltage += joltage_value
            
            # Muestra el proceso de ejemplo (descomenta para depuración)
            # print(f"Entrada: {line}")
            # print(f"Salida (12 dígitos): {largest_joltage_str}")
            
        print("\n--- Resultado Final ---")
        print(f"La nueva suma total de joltage es: {total_joltage}")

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