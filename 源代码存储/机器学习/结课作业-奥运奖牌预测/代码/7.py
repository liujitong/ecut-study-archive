#绘制奖牌折线图
import pandas as pd
import matplotlib.pyplot as plt

#读取文件summerOly_programs.csv
df = pd.read_csv('F:\\we will study\\2025年机器学习\\Data\\summerOly_programs.csv')

#找到所有的列名

print(df.columns)

# 找到所有年份列
year_columns = [col for col in df.columns if col.isdigit()]

# 打印所有年份列
print(year_columns)

#将所有的缺失值替换为0

df[year_columns] = df[year_columns].fillna(0)

## 找出所有非数值异常值，赋值为0

non_numeric_values = df[year_columns].apply(pd.to_numeric, errors='coerce').fillna(0)

# 将结果保存到文件

df[year_columns] = non_numeric_values
df[year_columns] = df[year_columns].astype(int)
df.to_csv('F:\\we will study\\2025年机器学习\\Data\\cleaned_summerOly_programs.csv', index=False)