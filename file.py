import pandas as pd
import numpy as np

dataframe1=pd.DataFrame({"Name":["A","B","C"],"Marks":[88,89,90],"rank":[2,3,4]})
# print(dataframe1[dataframe1["Marks"]>89])

dataframe4=pd.DataFrame(np.random.rand(6,3),columns=["A","B","C"])
# print(dataframe4)

dataset=pd.read_csv("data.csv")
# print(dataset[dataset['Value']>3000])
# print(dataset[["Industry_name_NZSIOC","Units"]])

# print(dataset)

# print(dataset.head())
# print(dataset.tail())
print(dataset.info())
# print(dataset.describe())


