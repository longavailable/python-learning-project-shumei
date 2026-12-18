# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 15:47:35 2026

@author: 刘小龙
"""

# json 模块
import json

data = {"name": "张飞", "age": 38, "city": "燕人"}
print(type(data), data)

# 编码 json.dumps()
ss = json.dumps(data)
print(id(ss), type(ss), ss)

# 解码 json.loads()
dict2 = json.loads(ss)
print(type(dict2), dict2)

# 编码+写入
with open("tmp.json", "w") as f:
    json.dump(data, f)

# 读取+解码
with open("tmp1.json","r") as f:
    data2 = json.load()

print(type(data2), data2)





