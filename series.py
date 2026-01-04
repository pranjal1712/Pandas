import pandas as pd

s = pd.Series([10, 20, 30, 40, 50])
print(s)
b= pd.Series([5, 15, 25, 35, 45] , index=['a','b','c','d','e'])
print(b)


print(s[2])
print(b[2] )  # Accessing by position])
print(b['c'])  # Accessing by label


result = s[s == 20]
print(result)


print(s[s==40])
print(b[b > 20])


indexes = s[s == 20].index
print(indexes)

c = s[s== 10].index
print(c)