# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 15:41:50 2026

@author: 刘小龙
"""

list01 = list("台阁生风")
print(id(list01), list01, len(list01))
list01.append("大雪纷飞")   # append()/extend()
print(id(list01), list01, len(list01))

set01 = set(list01)
print(id(set01), set01, len(set01))
set01.pop()
print(id(set01), set01, len(set01))

dict01 = dict(a=1, b = "河梁之谊")
print(id(dict01), dict01)
dict01["a"] = 2     # update({dict})
print(id(dict01), dict01)

