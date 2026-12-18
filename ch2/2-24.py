# -*- coding: utf-8 -*-
"""
Created on Fri Oct 16 15:39:54 2026

@author: 刘小龙
"""

a, b, c = 2, 3.14, 1+2j

d = 'python'

print(type(a), type(b), type(c))

print(type(a), float(a), type(float(a)))

e = a + b

f = a + c

print(e, f)
print(type(e), type(f))

g = "h"

print(g, str(b), repr(g),  repr(str(b)))

# %%
x, y = '3.14', '8'
print(type(x), type(y))

z = x + y
print(z)

print(eval(z))

z = float(x) + int(y)
print(z)

# %%

a = "123"
print(type(a))
b = str(a)
print(b, type(b))

c = repr(a)
print(c, type(c))

d = eval(a)
print(d, type(d))

# %%
print(str('a'))
print(repr('a'))
























