# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 15:42:12 2026

@author: 刘小龙
"""

def greet(name):
    print(f'Hello, {name}!')

greet(name="Alice")

#%%
class Dog:
    def __init__(self, name):
        self.name = name
        
    def bark(self):
        print(f'{self.name} is barking!')
        
dog01 = Dog("Buddy")        # 实例，具体例子
dog01.bark()
print(dog01.name)
