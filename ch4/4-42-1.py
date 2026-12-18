# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 16:31:13 2026

@author: 刘小龙
"""
# 空集合
set1 = set()
dict1 = {}  # 空字典

print(type(set1), type(dict1))

# set(iterable)
# str, list, tuple, dict, ...

set2 = set(["清风劲节", "尧年舜日"])
set3 = set(("调弦品竹", "论道经邦", "策名就列", "端本正源", "调弦品竹"))
print(type(set2), set2)
print(type(set3), set3)
set4 = set("调弦品竹")
print(set4)

set5 = { 1, 2, 3, 4, 4, 3, 2,1 }
print(type(set5), set5)

for s in set3:
    print(s)

for i, s in enumerate(set3):
    print(i, s)
    
l = len(set3)
print(l)
    






