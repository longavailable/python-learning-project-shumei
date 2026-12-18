# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 15:35:11 2026

@author: 刘小龙
"""

set1 = {"穆如清风", "气若幽兰", "耳目昭彰", "穆如清风"}
print(set1)
print(len(set1))

set1.remove("气若幽兰")
print(set1)
'''
set1.remove("春露秋霜")
print(set1)
'''
set1.discard("耳目昭彰")
print(set1)
set1.discard("耳目昭彰")
print(set1)

set1.add("骥子龙文")
print(set1)
set1.add("穆如清风")
print(set1)








