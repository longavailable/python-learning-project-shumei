# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 16:51:31 2026

@author: 刘小龙
"""

# 弹出元素 .pop()
str01 = "激湍之下必有深潭,高丘之下必有浚谷"
list01 = list(str01)
print(list01)
print(list01.pop(-5))
print(list01)
print(list01.pop())
print(list01)

#%%
# 堆栈 
#入栈 
str01 = "激湍之下必有深潭"
list01 = list(str01)
print(list01)
list01.append("高")
print(list01)

#出栈
list01.pop()
print(list01)
#%%
# 队列
# 入队
str01 = "激湍之下必有深潭"
list01 = list(str01)
print(list01)
list01.append("高")
print(list01)

# 出队
list01.pop(0)
print(list01)















