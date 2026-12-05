import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
# 导入summerOly_medal_counts.csv
#读取文件summerOly_medal_counts.csv
df = pd.read_csv('F:\\we will study\\2025年机器学习\\Data\\summerOly_medal_counts.csv')

#数据预处理
#将所有\xa0去掉
df['NOC'] = df['NOC'].str.replace('\xa0','')
#去掉尾部的空格（所有列）
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

#分析 United States 在1995-2004 2005-2008(郎平执教美国) 2019-2024年的奖牌平均数量

# Filter data for United States
us_data = df[(df['NOC'] == 'United States') & (df['Year'] >= 1995) & (df['Year'] <= 2024)]

# Calculate average medals from 1995 to 2004
medal_1995_2004 = us_data[(us_data['Year'] >= 1995) & (us_data['Year'] <= 2004)][['Gold', 'Silver', 'Bronze']].mean().sum()
medal_gold_1995_2004 = us_data[(us_data['Year'] >= 1995) & (us_data['Year'] <= 2004)][['Gold']].mean().sum()
medal_silver_1995_2004 = us_data[(us_data['Year'] >= 1995) & (us_data['Year'] <= 2004)][['Silver']].mean().sum()
medal_bronze_1995_2004 = us_data[(us_data['Year'] >= 1995) & (us_data['Year'] <= 2004)][['Bronze']].mean().sum()

# Calculate average medals from 2005 to 2008
medal_2005_2008 = us_data[(us_data['Year'] >= 2005) & (us_data['Year'] <= 2008)][['Gold', 'Silver', 'Bronze']].mean().sum()
medal_gold_2005_2008 = us_data[(us_data['Year'] >= 2005) & (us_data['Year'] <= 2008)][['Gold']].mean().sum()
medal_silver_2005_2008 = us_data[(us_data['Year'] >= 2005) & (us_data['Year'] <= 2008)][['Silver']].mean().sum()
medal_bronze_2005_2008 = us_data[(us_data['Year'] >= 2005) & (us_data['Year'] <= 2008)][['Bronze']].mean().sum()

# Calculate average medals from 2019 to 2024
medal_2019_2024 = us_data[(us_data['Year'] >= 2019) & (us_data['Year'] <= 2024)][['Gold', 'Silver', 'Bronze']].mean().sum()
medal_gold_2019_2024 = us_data[(us_data['Year'] >= 2019) & (us_data['Year'] <= 2024)][['Gold']].mean().sum()
medal_silver_2019_2024 = us_data[(us_data['Year'] >= 2019) & (us_data['Year'] <= 2024)][['Silver']].mean().sum()
medal_bronze_2019_2024 = us_data[(us_data['Year'] >= 2019) & (us_data['Year'] <= 2024)][['Bronze']].mean().sum()

# 绘制奖牌数量差异的柱状图
# 设置x轴标签
x = ['1995-2004', '2005-2008（郎平执教）', '2019-2024']

# 设置总奖牌数、金牌、银牌、铜牌的y轴数据
y_total = [medal_1995_2004, medal_2005_2008, medal_2019_2024]
y_gold = [medal_gold_1995_2004, medal_gold_2005_2008, medal_gold_2019_2024]
y_silver = [medal_silver_1995_2004, medal_silver_2005_2008, medal_silver_2019_2024]
y_bronze = [medal_bronze_1995_2004, medal_bronze_2005_2008, medal_bronze_2019_2024]

# 设置柱状图宽度
bar_width = 0.2

# 设置柱状图在x轴上的位置
r1 = np.arange(len(y_total))
r2 = [x + bar_width for x in r1]
r3 = [x + bar_width for x in r2]
r4 = [x + bar_width for x in r3]

# 绘制柱状图
plt.bar(r1, y_total, color='blue', width=bar_width, edgecolor='grey', label='总数')
plt.bar(r2, y_gold, color='gold', width=bar_width, edgecolor='grey', label='金牌')
plt.bar(r3, y_silver, color='silver', width=bar_width, edgecolor='grey', label='银牌')
plt.bar(r4, y_bronze, color='brown', width=bar_width, edgecolor='grey', label='铜牌')

# 添加标签
plt.xlabel('时期', fontweight='bold')
plt.ylabel('平均奖牌数', fontweight='bold')
plt.title('不同时期美国女排平均奖牌数对比（郎平执教期间）', fontsize=14, fontweight='bold')
plt.xticks([r + bar_width for r in range(len(y_total))], x)

# Annotate the bars with the medal counts
for i in range(len(r1)):
  plt.text(r1[i], y_total[i], f'{y_total[i]:.2f}', ha='center', va='bottom', fontsize=10)
  plt.text(r2[i], y_gold[i], f'{y_gold[i]:.2f}', ha='center', va='bottom', fontsize=10)
  plt.text(r3[i], y_silver[i], f'{y_silver[i]:.2f}', ha='center', va='bottom', fontsize=10)
  plt.text(r4[i], y_bronze[i], f'{y_bronze[i]:.2f}', ha='center', va='bottom', fontsize=10)

# 调整图片大小
fig = plt.gcf()
fig.set_size_inches(14, 8)
plt.tight_layout()

# Show legend
plt.legend()
# 导出图片
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\pic2\\郎平执教美国女排.png')

# Show the plot
plt.show()
