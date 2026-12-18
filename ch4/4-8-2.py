# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 16:46:38 2026

@author: 刘小龙
"""

# seq[start:end:step]
str01 = "绳解木断，水滴石穿"
#        1 2 3 4 5 6 7 8 9
list01 = list(str01)
tuple01 = tuple(str01)

#print(id(str01), id(list01), id(tuple01))

'''
# 奇数位
str02 = str01[0:7:2]
list02 = list01[0:7:2]
tuple02 = tuple01[0:7:2]
'''
# 偶数位
str02 = str01[1:9:2]
list02 = list01[1:9:2]
tuple02 = tuple01[1:9:2]

#print(id(str02), id(list02), id(tuple02))
print(str02, list02, tuple02)

# 逆序偶数位
str02 = str01[6::-2]
list02 = list01[6::-2]
tuple02 = tuple01[6::-2]

#print(id(str02), id(list02), id(tuple02))
print(str02, list02, tuple02)

# 逆序
str02 = str01[::-1]
list02 = list01[::-1]
tuple02 = tuple01[::-1]

#print(id(str02), id(list02), id(tuple02))
print(str02, list02, tuple02)
list03 = list(reversed(str01))
print(list03)

str04 = str01[1:9] # 省略step
str05 = str01[2:]  # 省略end, step
str06 = str01[2::2] # 省略end
str07 = str01[::]   # 省略start, end, step
str08 = str01[:]

print(str04, str05, str06, str07, str08, sep='\n')

print(id(str01), id(str07), id(str08))
print(str02 is str07)
# %%

str01 = "绳解木断，水滴石穿"

str02 = str01[::]
str03 = str01[:]

print(id(str01), id(str02), id(str03))
print(str01 is str02)


