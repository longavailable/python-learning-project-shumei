# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 15:51:44 2026

@author: 刘小龙
"""

# 增加单个元素
list01 = list('唯天下之静者')
print(list01, len(list01))
list01.append("乃能见微知著")
print(list01, len(list01))

#%%
# 等效写法
list01 = list('唯天下之静者')
print(list01, len(list01))
list02 = list01 + ["乃能见微知著"]
print(list02, len(list02))

#%%
# 增加多个元素 forloop + apeend
list01 = list('唯天下之静者')
print(list01, len(list01))
for c in "乃能见微知著":
    list01.append(c)
print(list01, len(list01))
#%%
# 增加多个元素 extend()
list01 = list('唯天下之静者')
print(list01, len(list01))
list01.extend("乃能见微知著")
print(list01, len(list01))

#%%
# index 正索引 0 至 n-1; 负索引 -1 至 -n
# slice 不受上面规则限制
# 增加多个元素 切片 start = n
list01 = list('唯天下之静者')
print(list01, len(list01))
list01[len(list01):] = list("乃能见微知著")
print(list01, len(list01))








