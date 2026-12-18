# -*- coding: utf-8 -*-
"""
Created on Tue Nov 10 15:45:01 2026

@author: 刘小龙
"""

from random import normalvariate, seed
seed(888)
for i in range(46):
    score = normalvariate(80, 20)
    score = round(score)
    print(i, score, end = " ")
    #if score < 60: continue
    if score < 60: 
        print("加油")
        continue
    print("恭喜你，合格")