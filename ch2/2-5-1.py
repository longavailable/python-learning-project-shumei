# -*- coding: utf-8 -*-
"""
Created on Tue Oct 20 16:35:54 2026

@author: 刘小龙
"""

import math

# 常数
p = math.pi

r = 5 # eval(input("请输入半径："))

area = p * math.pow(r, 2)

print(f"圆面积为{area:.2f}")

# 常量
na = math.nan

print("数媒2681" == na)

angle = 90

angle_r = math.radians(angle)
# 正弦函数——输入弧度制
print(math.sin(angle_r))
