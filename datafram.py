import pandas as pd

a = pd.DataFrame(
    {
        "Name" : ["Alice", "Bob", "Charlie", "David", "Eva"],
        "Age" : [24, 27, 22, 32, 29],
        "City" : ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
    }
)

#rint(a)
#pint(a['Name'])



#print(a[a['Age'] == 27])

#print(a.loc[3])  # Accessing row by label

#print(a.iloc[1])  # Accessing row by position

#print(a.loc[a["Name"] == "Bob"])

#print(a.loc[0:3, "Name"])

#print(a.loc[0 , "Age"])

#print(a.iloc[0,2])

#print(a.iloc[0, 0])

#a.drop("Name", axis=1, inplace=True)
#a.drop(2, inplace=True)
#a.drop(a[a["Age"] == 27].index, inplace=True)
#a["Gender"] = ["Female", "Male", "Male", "Male", "Female"]
#
# print(a)


#print(a.tail(1))

#print(a.head(3))




#print(a.shape)
#print(a.dtypes)

#print(a.info())

#print(a.columns)


print(a.describe())