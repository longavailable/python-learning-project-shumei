# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 17:05:21 2026

@author: 刘小龙
"""

# [] 或 list()
list01 = [1, 2, 3, 4, 5]
'''
list02 = list01 * 2
print(list02)
'''
list03 = [ x ** 2 for x in list01 if x != 3 ]
print(list03)