# -*- coding: utf-8 -*-
"""
Created on Fri Nov 13 15:38:46 2026

@author: 刘小龙
"""

print(1)
try:
    print(2)
    a = 1   #1/0    
    print(3)

except Exception as eeee:
    print(4, eeee)
else: 
    print(5)
finally:
    print(6)
print(7)
    
    
    
'''
except ZeroDivisionError:
    print("ZeroDivisionError")
'''