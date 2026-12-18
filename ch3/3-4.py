# -*- coding: utf-8 -*-
"""
Created on Tue Nov  3 15:46:03 2026

@author: 刘小龙
"""

x, y = eval(input('请输入两个数字（逗号分割）：'))

if x > y: 
    x, y = y, x

print("从小打大排序为：", x, y)