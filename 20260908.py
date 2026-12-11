'''
**************************************
*  @Author  ：   tonyguo@gopro.com
*  @Time    ：   11/18/2026 10:23 PM
*  @Project :   Leetcode
*  @FileName:   20260908.py
*  @Function:   tony add
**************************************
'''

import numpy as np

def myatoi(s):
    s = s.strip()
    if not s:
        return 0
    sign, start, ret = 1, 1, 0
    int_max = 2 ** 31 - 1
    int_min = -2 ** 31
    boundary = int_max // 10

    if s[0] == '-':
        sign = -1
    elif s[0] != '+':
        start = 0

    for i in range(start, len(s)):
        if not '0' <= s[i] <= '9':
            break
        if ret > boundary or ret == boundary and s[i] > '7':
            return int_max if sign == 1 else int_min
        ret = ret * 10 + ord(s[i]) - ord('0')
    return ret * sign


def transpose(matrix: list[list[int]]):
    row = len(matrix)
    col = len(matrix[0])
    print(row, col)
    dest_matrix = [[0 for i in range(col)] for j in range(row)]

    for j in range(row):
        for i in range(col):
            dest_matrix[i][j] = matrix[j][i]

    print(dest_matrix)
    return dest_matrix
if __name__ == '__main__':
    print('please input str then can conver to int')
    s = '  -42'
    print(myatoi(s))

    a = [[1,2,3],[4,5,6],[7,8,9]]
    transposed = transpose(a)

