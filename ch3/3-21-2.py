# -*- coding: utf-8 -*-
"""
Created on Tue Nov 10 16:10:01 2026

@author: 刘小龙
"""

str1= "Live updates: 1 Human remains found, search on for the 2nd black box"

for c in str1:
    if c.isdigit():
        #print()
        print(f"\n{c} is a digit. That's the end.")
        break
    
    print(c, end = "")
else:
    print("\nNo digit.")