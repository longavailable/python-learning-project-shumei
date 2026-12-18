# -*- coding: utf-8 -*-
"""
Created on Tue Nov  3 15:58:29 2026

@author: 刘小龙
"""

import math

a, b, c = eval(input("请输入一二次方程a*x^2+bx+c=0的西数（逗号分割）："))

print(f'待求解的方程为:{a}x^2 + {b}x + {c} = 0')

delta = b**2 - 4 * a * c

if delta > 0:
    print("方程有两个实数解")
    x1 = (-b + delta**0.5)/2/a
    x2 = (-b - math.sqrt(delta))/(2*a)
    print(f'方程的解分别为：x1={x1}, x2={x2}')
elif delta == 0:
    print("方程有一个实数解")
    x1 = (-b + delta**0.5)/2/a
    print(f'方程的解分别为：x1={x1}')
else:
    print("方程没有实数解")