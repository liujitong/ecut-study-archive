import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv('F:\\we will study\\2025年机器学习\\Data\\summerOly_medal_counts.csv')
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False
# 数据预处理
# 将所有\xa0去掉
df['NOC'] = df['NOC'].str.replace('\xa0','')
# 去掉尾部的空格（所有列）
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

# 将Year列转换为整数类型
df['Year'] = df['Year'].astype(int)

# 筛选出NOC为China和USA的数据
china_data = df[(df['NOC'] == 'China') & (df['Year'] >= 2000) & (df['Year'] <= 2024)]
usa_data = df[(df['NOC'] == 'United States') & (df['Year'] >= 2000) & (df['Year'] <= 2024)]

# 中国金牌预测值
china_gold_predict = [28, 34, 47, 36, 25, 37, 40]
china_silver_predict = [15, 17, 23, 30, 20, 28, 26]
china_bronze_predict = [13, 14, 28, 25, 26, 21, 25]
china_total_predict = [56, 65, 98, 91, 71, 86, 91]

# 美国金牌预测值
usa_gold_predict = [37, 37, 36, 46, 45, 40, 40]
usa_silver_predict = [25, 38, 39, 25, 36, 34, 42]
usa_bronze_predict = [34, 27, 36, 30, 38, 32, 42]
usa_total_predict = [96, 102, 111, 101, 119, 106, 124]

# 获取实际值
years = [2000, 2004, 2008, 2012, 2016, 2020, 2024]
china_gold_actual = china_data[china_data['Year'].isin(years)]['Gold'].tolist()
china_silver_actual = china_data[china_data['Year'].isin(years)]['Silver'].tolist()
china_bronze_actual = china_data[china_data['Year'].isin(years)]['Bronze'].tolist()
china_total_actual = china_data[china_data['Year'].isin(years)]['Total'].tolist()

usa_gold_actual = usa_data[usa_data['Year'].isin(years)]['Gold'].tolist()
usa_silver_actual = usa_data[usa_data['Year'].isin(years)]['Silver'].tolist()
usa_bronze_actual = usa_data[usa_data['Year'].isin(years)]['Bronze'].tolist()
usa_total_actual = usa_data[usa_data['Year'].isin(years)]['Total'].tolist()

# 计算R²值
def calculate_r2(actual, predict):
  ss_res = np.sum((np.array(actual) - np.array(predict)) ** 2)
  ss_tot = np.sum((np.array(actual) - np.mean(actual)) ** 2)
  r2 = 1 - (ss_res / ss_tot)
  return r2

china_gold_r2 = calculate_r2(china_gold_actual, china_gold_predict)
china_silver_r2 = calculate_r2(china_silver_actual, china_silver_predict)
china_bronze_r2 = calculate_r2(china_bronze_actual, china_bronze_predict)
china_total_r2 = calculate_r2(china_total_actual, china_total_predict)

usa_gold_r2 = calculate_r2(usa_gold_actual, usa_gold_predict)
usa_silver_r2 = calculate_r2(usa_silver_actual, usa_silver_predict)
usa_bronze_r2 = calculate_r2(usa_bronze_actual, usa_bronze_predict)
usa_total_r2 = calculate_r2(usa_total_actual, usa_total_predict)

# 绘制中国的散点图，来展示预测值和实际值的对比
plt.figure(figsize=(12, 8))

plt.plot(years, china_gold_predict, label='中国金牌预测', marker='o')
plt.plot(years, china_silver_predict, label='中国银牌预测', marker='o')
plt.plot(years, china_bronze_predict, label='中国铜牌预测', marker='o')
plt.plot(years, china_total_predict, label='中国总数预测', marker='o')

plt.plot(years, china_gold_actual, label='中国金牌实际', marker='x')
plt.plot(years, china_silver_actual, label='中国银牌实际', marker='x')
plt.plot(years, china_bronze_actual, label='中国铜牌实际', marker='x')
plt.plot(years, china_total_actual, label='中国总数实际', marker='x')

# 标注具体值
for i, txt in enumerate(china_gold_predict):
  plt.annotate(txt, (years[i], china_gold_predict[i]), textcoords="offset points", xytext=(0,10), ha='center')
for i, txt in enumerate(china_silver_predict):
  plt.annotate(txt, (years[i], china_silver_predict[i]), textcoords="offset points", xytext=(0,10), ha='center')
for i, txt in enumerate(china_bronze_predict):
  plt.annotate(txt, (years[i], china_bronze_predict[i]), textcoords="offset points", xytext=(0,10), ha='center')
for i, txt in enumerate(china_total_predict):
  plt.annotate(txt, (years[i], china_total_predict[i]), textcoords="offset points", xytext=(0,10), ha='center')

for i, txt in enumerate(china_gold_actual):
  plt.annotate(txt, (years[i], china_gold_actual[i]), textcoords="offset points", xytext=(0,-15), ha='center')
for i, txt in enumerate(china_silver_actual):
  plt.annotate(txt, (years[i], china_silver_actual[i]), textcoords="offset points", xytext=(0,-15), ha='center')
for i, txt in enumerate(china_bronze_actual):
  plt.annotate(txt, (years[i], china_bronze_actual[i]), textcoords="offset points", xytext=(0,-15), ha='center')
for i, txt in enumerate(china_total_actual):
  plt.annotate(txt, (years[i], china_total_actual[i]), textcoords="offset points", xytext=(0,-15), ha='center')
  plt.xlabel('年份')
  plt.xticks(years)
  plt.ylabel('奖牌数')
  plt.title(f'中国奖牌预测与实际对比（2000-2024）\n金牌$R^2$: {china_gold_r2:.2f}, 银牌$R^2$: {china_silver_r2:.2f}, 铜牌$R^2$: {china_bronze_r2:.2f}, 总数$R^2$: {china_total_r2:.2f}')
  plt.legend()
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\China_Medal_Predictions_vs_Actuals.png')
plt.show()

# 绘制美国的散点图，来展示预测值和实际值的对比
plt.figure(figsize=(12, 8))

plt.plot(years, usa_gold_predict, label='美国金牌预测', marker='o')
plt.plot(years, usa_silver_predict, label='美国银牌预测', marker='o')
plt.plot(years, usa_bronze_predict, label='美国铜牌预测', marker='o')
plt.plot(years, usa_total_predict, label='美国总数预测', marker='o')

plt.plot(years, usa_gold_actual, label='美国金牌实际', marker='x')
plt.plot(years, usa_silver_actual, label='美国银牌实际', marker='x')
plt.plot(years, usa_bronze_actual, label='美国铜牌实际', marker='x')
plt.plot(years, usa_total_actual, label='美国总数实际', marker='x')

# 标注具体值
for i, txt in enumerate(usa_gold_predict):
  plt.annotate(txt, (years[i], usa_gold_predict[i]), textcoords="offset points", xytext=(0,10), ha='center')
for i, txt in enumerate(usa_silver_predict):
  plt.annotate(txt, (years[i], usa_silver_predict[i]), textcoords="offset points", xytext=(0,10), ha='center')
for i, txt in enumerate(usa_bronze_predict):
  plt.annotate(txt, (years[i], usa_bronze_predict[i]), textcoords="offset points", xytext=(0,10), ha='center')
for i, txt in enumerate(usa_total_predict):
  plt.annotate(txt, (years[i], usa_total_predict[i]), textcoords="offset points", xytext=(0,10), ha='center')

for i, txt in enumerate(usa_gold_actual):
  plt.annotate(txt, (years[i], usa_gold_actual[i]), textcoords="offset points", xytext=(0,-15), ha='center')
for i, txt in enumerate(usa_silver_actual):
  plt.annotate(txt, (years[i], usa_silver_actual[i]), textcoords="offset points", xytext=(0,-15), ha='center')
for i, txt in enumerate(usa_bronze_actual):
  plt.annotate(txt, (years[i], usa_bronze_actual[i]), textcoords="offset points", xytext=(0,-15), ha='center')
for i, txt in enumerate(usa_total_actual):
  plt.annotate(txt, (years[i], usa_total_actual[i]), textcoords="offset points", xytext=(0,-15), ha='center')

plt.xlabel('年份')
plt.xticks(years)
plt.ylabel('奖牌数')
plt.title(f'美国奖牌预测与实际对比（2000-2024）\n金牌$R^2$: {usa_gold_r2:.2f}, 银牌$R^2$: {usa_silver_r2:.2f}, 铜牌$R^2$: {usa_bronze_r2:.2f}, 总数$R^2$: {usa_total_r2:.2f}')
plt.legend()
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\United_States_Medal_Predictions_vs_Actuals.png')
plt.show()