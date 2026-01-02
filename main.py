import numpy as np
import pandas as pd
import matplotlib as plt
import seaborn as sns

#data reading
df = pd.read_csv('insurance.csv')
#print(df)
#print(df.shape)
#print(df.info)
print(df.describe())
