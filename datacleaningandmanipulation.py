import pandas as pd
import numpy as np
# df=pd.read_csv("data.csv")
# print(df.isnull())
# print(df.isnull().sum())
data ={
    "name":["A","B","C","D"],
    "age":[26,25,27,np.nan],
    "degree":["BE","Btech","BSc",np.nan],
    "score":[8,7,10,9],
    "email":["tech@gmail.com",np.nan,np.nan,np.nan]
}

df=pd.DataFrame(data)
print(df)
# print(df.isnull())
# print(df.isnull().sum())

df["age"]=df["age"].fillna(2)
# print(df)

df["age"]=df["age"].fillna(df["age"].mean())
# print(df)

# df1=df.dropna(axis=1)
# print(df1)

dataframe_rename=df.rename(columns={"name":"student_name"},inplace=True)
dataframe_rename1=df.rename(columns={"age":"student_age","degree":"student_degree"},inplace=True)
# print(df)

# print(df.dtypes)
df["student_age"]=df["student_age"].astype("Int32")
# print(df.dtypes)
# print(df)

sorted=df.sort_values(["age"],ascending=[True])
# print(sorted)

conditional_sort=df[(df["age"]>25) & (df["score"]>8)]
# print(conditional_sort)

def high_score(x):
    return x+10

df["score"]=df["score"].apply(high_score)
# print(df)

df["age"]=df["age"].apply(lambda x:x+10)
# print(df)

# print(df.duplicated())

df.drop_duplicates(inplace=True)
# print(df)

df["name"]=df["name"].str.lower()
# print(df)

contains_in_df=df["email"].str.contains("@")
print(contains_in_df)