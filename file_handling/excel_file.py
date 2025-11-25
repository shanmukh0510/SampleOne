import pandas as pd
#read entire Excel file

df = pd.read_excel(r"C:\Users\shanm\Downloads\FSI-2023-DOWNLOAD.xlsx")
print(df)

#read specific sheet
df = pd.read_excel(r"C:\Users\shanm\Downloads\FSI-2023-DOWNLOAD.xlsx", sheet_name="Sheet2")
print(df)

df = pd.read_excel(r"C:\Users\shanm\Downloads\FSI-2023-DOWNLOAD.xlsx", sheet_name="Sheet2", usecols=["name","age"])
print(df)


#Write data into Excel

data = {
    "name":["ravi","sita"],
    "SalARY":[10,20]
}

df= pd.DataFrame(data)

print(df)

df.to_excel("data.xlsx",index=False)








