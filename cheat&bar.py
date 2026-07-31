# -*- coding: utf-8 -*-
"""
Created on Fri Feb  6 22:04:34 2026

@author: nasre
"""
import pandas as pd
from itertools import combinations

# پاسخ‌های آزمون
data = {
    "دانش‌آموز": ["علی", "سارا", "مهدی", "نرگس"],
    "Q1": ["A", "B", "A", "C"],
    "Q2": ["C", "D", "C", "A"],
    "Q3": ["B", "A", "B", "D"],
    "Q4": ["D", "C", "D", "B"]
}

df = pd.DataFrame(data).set_index("دانش‌آموز")

def similarity(s1, s2):
    return (s1 == s2).mean() * 100

results = []

for s1, s2 in combinations(df.index, 2):
    sim = similarity(df.loc[s1], df.loc[s2])
    results.append([s1, s2, round(sim, 1)])

cheat_df = pd.DataFrame(
    results, columns=["دانش‌آموز ۱", "دانش‌آموز ۲", "درصد شباهت"]
)

print(cheat_df)


import matplotlib.pyplot as plt

plt.bar(    cheat_df["دانش‌آموز ۱"] + " - " + cheat_df["دانش‌آموز ۲"],
    cheat_df["درصد شباهت"]
)

plt.xlabel("زوج دانش‌آموزان")
plt.ylabel("درصد شباهت پاسخ‌ها")
plt.title("تحلیل شباهت پاسخ‌ها برای تشخیص تقلب")
plt.show()
