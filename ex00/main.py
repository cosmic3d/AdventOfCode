#!/usr/bin/env python
# -*- coding: utf-8 -*-

def main():
    zero_count_pass = 0
    dial_number = 50
    input_file = "input.txt"
    with open(input_file , 'r') as f:
        lines = f.readlines()
    for line in lines:
        prev_dial_number = dial_number
        direction = line[:1]
        rotation = int(line[1:])
        zero_count_pass += rotation // 100
        rotation %= 100
        #print(f'Rotation: {rotation}')
        if (direction == "L"):
            if (dial_number - rotation <= 0 and dial_number > 0):
                zero_count_pass += 1
            dial_number -= rotation
            if (dial_number < 0):
                dial_number += 100
        else:
            if (dial_number + rotation >= 100):
                zero_count_pass += 1
            dial_number += rotation
            if (dial_number >= 100):
                dial_number -= 100
        print(f'{line[:-1]} = {prev_dial_number} - {rotation} = {dial_number} ZERO_COUNT = {zero_count_pass}')
    print(f'Zero count pass is: {zero_count_pass}')
    return 0

if __name__ == "__main__":
    main()