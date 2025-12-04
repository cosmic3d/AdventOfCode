#!/usr/bin/env python
# -*- coding: utf-8 -*-

def is_wrong_id(id: str):
    char_len = len(id)
    if (id is None or char_len < 2):
        return False
    divisors = [d for d in range(1, char_len + 1) if char_len % d == 0 and d != char_len]
    for divisor in divisors:
        chunks = []
        for i in range(0, char_len, divisor):
            chunks.append(id[i:i+divisor])
        if (all(j == chunks[0] for j in chunks[1:])): #utilizar un for normal
            return True
    return False

def main():
    result = 0
    input_file = "C:/Users/JesúsNavarroRomero/AdventOfCode/ex01/input.txt"
    with open(input_file , 'r') as f:
        id_ranges = [first_range.split('-') for first_range in f.read().split(sep=',')]
    for id_range in id_ranges:
        id_range = [s.lstrip('0') for s in id_range]
        start = int(id_range[0])
        end = int(id_range[1])
        i = start
        while (i <= end):
            if (is_wrong_id(str(i))):
                print(result)
                result += i
            i += 1
    print(result)

    return 0

if __name__ == "__main__":
    main()