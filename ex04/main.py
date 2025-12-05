# #!/usr/bin/env python

def is_deleted_range(int_range: list):
    if (int_range[0] == -1 and int_range[1] == -1):
        return True
    return False

def recalculate_ranges(int_ranges: list, i: int, j: int):
    # Completamente fuera, no hacemos nada
    if ((int_ranges[j][0] < int_ranges[i][0] and int_ranges[j][1] < int_ranges[i][0]) or (int_ranges[j][0] > int_ranges[i][1] and int_ranges[j][1] > int_ranges[i][1])):
        return 0
    # Completamente dentro, invalidamos alguno
    if (int_ranges[j][0] >= int_ranges[i][0] and int_ranges[j][1] <= int_ranges[i][1]):
        int_ranges[j][0] = -1
        int_ranges[j][1] = -1
        return 1
    if (int_ranges[i][0] >= int_ranges[j][0] and int_ranges[i][1] <= int_ranges[j][1]):
        int_ranges[i][0] = -1
        int_ranges[i][1] = -1
        return 1
    # Parcialmente dentro por izquierda, se unen (modificamos i e invalidamos j)
    if (int_ranges[j][0] < int_ranges[i][0] and int_ranges[j][1] <= int_ranges[i][1]):
        int_ranges[i][0] = int_ranges[j][0]
        int_ranges[j][0] = -1
        int_ranges[j][1] = -1
        return 1
    # Parcialmente dentro por derecha, se unen (modificamos i e invalidamos j)
    if (int_ranges[j][0] >= int_ranges[i][0] and int_ranges[j][1] > int_ranges[i][1]):
        int_ranges[i][1] = int_ranges[j][1]
        int_ranges[j][0] = -1
        int_ranges[j][1] = -1
        return 1
def consolidate_ranges(int_ranges: list):
    changes = 0
    ranges_len = len(int_ranges)
    i = 0
    while (i < ranges_len):
        if (is_deleted_range(int_ranges[i])):
            i += 1
            continue
        j = 0
        while (j < ranges_len):
            if (j == i or is_deleted_range(int_ranges[j])):
                j += 1
                continue
            if (is_deleted_range(int_ranges[i])):
                i += 1
                j = 0
                continue
            changes += recalculate_ranges(int_ranges, i, j)
            j += 1
        i += 1
    i = 0
    while (i < ranges_len):
        if (is_deleted_range(int_ranges[i])):
            int_ranges.pop(i)
            ranges_len -= 1
            i -= 1
        i += 1
    print(f'There has been {changes} changes in the ranges :)')
    return int_ranges

def get_int_ranges(id_ranges):
    changes = -1
    int_ranges = []
    for id_range in id_ranges:
        int_range = [int(x) for x in id_range.split("-")]
        int_ranges.append(int_range)

    return int_ranges

def main():
    input_file = "input.txt" # Ajusta la ruta a tu archivo si es necesario

    id_ranges = []
    ids = []
    grab_ids = False
    with open(input_file , 'r') as f:
        lines = f.readlines()
    for line in lines:
        if (line == "\n"):
            grab_ids = True
            continue
        if (not grab_ids):
            id_ranges.append(line.rstrip("\n"))
        else:
            ids.append(int(line))
    fresh_count = 0
    valid_ids_count = 0
    int_ranges = get_int_ranges(id_ranges)
    for i in range(10):
        consolidate_ranges(int_ranges)
    for id in ids:
        for int_range in int_ranges:
            if (id >= int_range[0] and id <= int_range[1]):
                fresh_count += 1
                break
    for int_range in int_ranges:
        valid_ids_count += int_range[1] - int_range[0] + 1
    print(f'There are {fresh_count} fresh ingredients!')
    print(f'There are {valid_ids_count} valid ids!')
if __name__ == "__main__":
    # La configuración del límite de recursión no es necesaria para este código
    # porque usamos bucles iterativos en lugar de recursión.
    main()