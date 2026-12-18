# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 15:38:25 2026

@author: 刘小龙
"""
a, b = 10, 20
expr1 = a == b

expr2 = a > b

expr3 = a <= b

print(expr1, expr2, expr3)

str1 = "Life is short, using Python"

expr4 = 'o' in str1

expr5 = 'O' in str1

expr6 = 'A' not in str1

print(expr4, expr5, expr6)

x = 2
y = x
z = 2 #x.copy()

print(x,y, z)
print(id(x), id(y),id(z))

expr7 = x is y
expr8 = y is not z
expr81 = not y is z
expr9 = x is z
expr10 = x == z

print(expr7, expr8, expr81, expr9, expr10)


x,y = 7, 3

print(x, y)

y *= x

print(x, y)
# %%

x,y = 7, 3
y /= x

print(x, y)














