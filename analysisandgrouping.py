import pandas as pd

data ={
    "name":["Asha","Ravi","Kiran","Meena","Arjun","Divya"],
    "department":["IT","HR","IT","finance","HR","finance"],
    "gender":["F","M","M","F","M","F"],
    "salary":[40000,30000,50000,35000,30000,40000],
    "joindate":[
        "2025-01-10",
        "2020-05-15",
        "2022-04-20",
        "2023-06-30",
        "2020-10-10",
        "2021-03-10"
    ]
}

dataframe=pd.DataFrame(data)
# print(dataframe)

#groupby
avg_salary=dataframe.groupby("department")["salary"].mean()
count_employees=dataframe.groupby("department")["name"].count()
sum_salary=dataframe.groupby("department")["salary"].sum()
# print("aggregated funtion sum",sum_salary)
# print("aggregated function count",count_employees)
# print("aggregated function average salary",avg_salary)

multiple_aggregations=dataframe.groupby("department")["salary"].agg(["mean","sum","count"])
# print(multiple_aggregations)

#merging and joining
incentive = {
    "name":["Asha","Ravi","Kiran","Meena","Arjun","Divya"],
    "incentive":[10000,10000,10000,10000,10000,10000]
}

incentive_dataframe=pd.DataFrame(incentive)
print(incentive_dataframe)

merged_dataframe =pd.merge(dataframe,incentive_dataframe,on="name")
print(merged_dataframe)

#concatination
concatination_dataframe=pd.concat([dataframe,incentive_dataframe])
print(concatination_dataframe)

#changing date field

dataframe["joindate"]=pd.to_datetime(dataframe["joindate"])
dataframe["year"]=dataframe["joindate"].dt.year
dataframe["month"]=dataframe["joindate"].dt.month

#correlation analysis
dataframe["experiance"]=[2,3,1,5,2,4]

correlate_analysis=dataframe[["salary","experiance"]].corr()
print(correlate_analysis)