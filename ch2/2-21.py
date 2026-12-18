# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 16:25:04 2026

@author: 刘小龙
"""

x, y = 10, 7

print(bin(x), bin(y))

# 按位与 x & y # 10

print(x & y)

# 按位或 |
'''
    1010
|   0111
---------
    1111 (15)

'''
#  
print(x | y)

'''
-7
  10000111
 ~11111000
 +       1
  11111001

'''