import pandas as pd

print("Extracted Data")

data = {
    "id" :[1,2,3,4,5],
    "Name":["Daya","Jetha","Babita","Iyer","Champak"],
    "Age":[34,56,23,67,89]
}

df=pd.DataFrame(data)
print(df)
