# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 16:32:59 2026

@author: 刘小龙
"""

import copy
set1 = {"力学笃行", "行远自迩"}
set2 = copy.copy(set1)
set3 = set2.copy()
print(id(set1), id(set2), id(set3))