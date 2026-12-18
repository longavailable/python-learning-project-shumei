# -*- coding: utf-8 -*-
"""
Created on Tue Oct 27 17:04:57 2026

@author: 刘小龙
"""

str1 = "ABCDEFG"

str2 = str1.center(10, "*")

str3 = str1.ljust(10, "-")

str4 = str1.rjust(10, "=")

str5 = str1.zfill(10)

print(str2, str3, str4, str5)