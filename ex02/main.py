#!/usr/bin/env python
# -*- coding: utf-8 -*-

def get_largest_joltage(line: str):
    largest_joltage = 0
    line_len = len(line)
    i = 0
    while (i < line_len - 1):
        j = i + 1
        while (j < line_len):
            # print(line[i] + line[j])
            new_joltage = int(line[i] + line[j])
            if (new_joltage > largest_joltage):
                largest_joltage = new_joltage
            j += 1
        i += 1
    # print(largest_joltage)
    return largest_joltage

def main():
    result = 0
    input_file = "input.txt"
    with open(input_file , 'r') as f:
        lines = [l.rstrip('\n') for l in f.readlines()]
    for line in lines:
        result += get_largest_joltage(line)
    print(result)

    return 0

if __name__ == "__main__":
    main()