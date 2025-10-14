# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 14:03:38 2025

@author: LAB
"""
def medianOf2(a, b):
    # merge both the arrays
    c = a + b
    c.sort()
    len_c = len(c)

    # if length of array is even
    if len_c % 2 == 0:
        return (c[len_c // 2] + c[len_c // 2 - 1]) / 2.0

    # if length of array is odd
    else:
        return c[len_c // 2]

if __name__ == "__main__":
    a = [1,2]
    b = [3]
    print(medianOf2(a, b))