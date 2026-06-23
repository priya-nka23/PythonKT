##Pandas Library in Python

#Pandas is a powerful Python library used for data manipulation, analysis, and cleaning. It provides fast, flexible data structures like:
#Series (1D data)
#DataFrame (2D table like Excel)


# Why Pandas is Used?
#--> Python lists are not efficient for structured data
#-->Pandas makes data handling like Excel + SQL combine
#===================================================================
#Importing Pandas
import pandas as pd
#Core Features of Pandas
#-->1. DataFrame (Most Important Feature)- Like Excel table (rows + columns)

data = {
    "name": ["Priyanka", "Rahul"],
    "age": [25, 30]
}

df = pd.DataFrame(data)
print(df)
"""===================================="""
#2. Series (1D Data Structure)
s = pd.Series([10, 20, 30])
print(s)

"""====================================="""
#3. Handles Large Data Efficiently - Pandas can handle:
#millions of rows
#structured datasets

"""======================================"""
#4. Data Cleaning (VERY IMPORTANT)
df.dropna()      # remove missing values
df.fillna(0)     # replace missing values

"""======================================"""
#5. Filtering Data
df[df["age"] > 25]

#6. Column Operations
df["age_double"] = df["age"] * 2

#7. Reading Files (Very Powerful)
df = pd.read_csv("data.csv")
df = pd.read_excel("data.xlsx")
"""======================================="""
#8. Grouping Data (Analytics Feature)
df.groupby("age").count()

#9. Sorting Data
df.sort_values("age")

#10. Merging / Joining Data
pd.merge(df1, df2, on="id")

#Real-World Use Cases of Pandas
#1. Data Science & Analytics
sales_data = pd.read_csv("sales.csv")

#Used in: business reports , dashboards
#2. Finance Systems
stock_prices = pd.DataFrame(...)

#Used in: stock analysis ,  trading systems
#3. Machine Learning Preprocessing
df.fillna(df.mean())
# Used before training ML models
