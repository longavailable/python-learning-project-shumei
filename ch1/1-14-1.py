# -*- coding: utf-8 -*-
"""
Created on Sun Sep 20 15:47:42 2026

@author: 刘小龙
"""
ss = input()
name = input('请输入你的姓名：')
print(name, type(name))
#%%
age = input('年龄：')
print(age, type(age))
#age4 = age + 5
age2 = int(age)
print(age2, type(age2))
age3 = age2 + 5
print('再过5年，几岁啦',age3)



job = input('工作：')
print(name, age, job)

print(name, age, job, sep=';')  # 默认 end = '\n'
print(name, age, job, sep='+')
print(name, age, job, sep='\n')
print(name, age, job, end='')
print(name, age, job)