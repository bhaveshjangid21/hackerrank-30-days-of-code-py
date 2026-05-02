#!/bin/python3

import math
import os
import random
import re
import sys



if __name__ == '__main__':
    n = int(input().strip())
    binary_n  = bin(n)[2:]
    
    max_ones = 0
    current_ones = 0
    
    for digit in binary_n:
        if digit == '1':
            current_ones += 1
        
            if current_ones > max_ones:
                max_ones = current_ones
        else: 
            current_ones = 0
print(max_ones)