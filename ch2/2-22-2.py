# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 16:51:33 2026

@author: 刘小龙
"""

a, b, c,d ,e ,f = 1, 2, 3, 4, 5, 6

expr1 = not a > b and c + d or e == f

e1 = a > b
e2 = c + d
e3 = e==f
e4 = not e1
e5 = e4 and e2
e6 = e5 or e3
print(expr1, e6)
expr2 = ((not (a > b)) and (c + d)) or (e == f)
print(expr2)