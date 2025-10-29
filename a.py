import pandas as pd
df=pd.DataFrame([[4,8,1,9],[3,1,8,5],[1,5,3,0]],['x','y','z'],['a','b','c','d'])
print(df)
variance=df.var()
print("variance : \n",variance)
std=df.std()
print("Standard Variation : \n",std)
