# 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 导入summerOly_medal_counts.csv
#读取文件summerOly_medal_counts.csv
df = pd.read_csv('F:\\we will study\\2025年机器学习\\Data\\summerOly_medal_counts.csv')

#数据预处理
#将所有\xa0去掉
df['NOC'] = df['NOC'].str.replace('\xa0','')
#去掉尾部的空格（所有列）
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

#分析 China 在1980年-1994年、1995年-2000年、2001年-2012年以及2013年到2024年郎平执教期间的奖牌平均数量

# Filter data for China
china_data = df[(df['NOC'] == 'China') & (df['Year'] >= 1980) & (df['Year'] <= 2024)]

# Calculate average medals from 1980 to 1994
medal_1980_1994 = china_data[(china_data['Year'] >= 1980) & (china_data['Year'] <= 1994)][['Gold', 'Silver', 'Bronze']].mean().sum()
meadl_gold_1980_1994 = china_data[(china_data['Year'] >= 1980) & (china_data['Year'] <= 1994)][['Gold']].mean().sum()
meadl_sliver_1980_1994 = china_data[(china_data['Year'] >= 1980) & (china_data['Year'] <= 1994)][['Silver']].mean().sum()
meadl_bronze_1980_1994 = china_data[(china_data['Year'] >= 1980) & (china_data['Year'] <= 1994)][['Bronze']].mean().sum()

# Calculate average medals from 1995 to 2000
medal_1995_2000 = china_data[(china_data['Year'] >= 1995) & (china_data['Year'] <= 2000)][['Gold', 'Silver', 'Bronze']].mean().sum()
meadl_gold_1995_2000 = china_data[(china_data['Year'] >= 1995) & (china_data['Year'] <= 2000)][['Gold']].mean().sum()
meadl_sliver_1995_2000 = china_data[(china_data['Year'] >= 1995) & (china_data['Year'] <= 2000)][['Silver']].mean().sum()
meadl_bronze_1995_2000 = china_data[(china_data['Year'] >= 1995) & (china_data['Year'] <= 2000)][['Bronze']].mean().sum()

# Calculate average medals from 2001 to 2012
medal_2001_2012 = china_data[(china_data['Year'] >= 2001) & (china_data['Year'] <= 2012)][['Gold', 'Silver', 'Bronze']].mean().sum()
meadl_gold_2001_2012 = china_data[(china_data['Year'] >= 2001) & (china_data['Year'] <= 2012)][['Gold']].mean().sum()
meadl_sliver_2001_2012 = china_data[(china_data['Year'] >= 2001) & (china_data['Year'] <= 2012)][['Silver']].mean().sum()
meadl_bronze_2001_2012 = china_data[(china_data['Year'] >= 2001) & (china_data['Year'] <= 2012)][['Bronze']].mean().sum()

# Calculate average medals from 2013 to 2024
medal_2013_2024 = china_data[(china_data['Year'] >= 2013) & (china_data['Year'] <= 2024)][['Gold', 'Silver', 'Bronze']].mean().sum()
meadl_gold_2013_2024 = china_data[(china_data['Year'] >= 2013) & (china_data['Year'] <= 2024)][['Gold']].mean().sum()
meadl_sliver_2013_2024 = china_data[(china_data['Year'] >= 2013) & (china_data['Year'] <= 2024)][['Silver']].mean().sum()
meadl_bronze_2013_2024 = china_data[(china_data['Year'] >= 2013) & (china_data['Year'] <= 2024)][['Bronze']].mean().sum()

# 绘制奖牌数量对比柱状图
# 设置x轴标签
x = ['1980-1994', '1995-2000（郎平执教）', '2001-2012', '2013-2024（郎平执教）']
# 设置y轴数据：总奖牌数、金牌、银牌、铜牌
y_total = [medal_1980_1994, medal_1995_2000, medal_2001_2012, medal_2013_2024]
y_gold = [meadl_gold_1980_1994, meadl_gold_1995_2000, meadl_gold_2001_2012, meadl_gold_2013_2024]
y_silver = [meadl_sliver_1980_1994, meadl_sliver_1995_2000, meadl_sliver_2001_2012, meadl_sliver_2013_2024]
y_bronze = [meadl_bronze_1980_1994, meadl_bronze_1995_2000, meadl_bronze_2001_2012, meadl_bronze_2013_2024]

# Set bar width
bar_width = 0.2

# Set positions of the bars on the x-axis
r1 = np.arange(len(y_total))
r2 = [x + bar_width for x in r1]
r3 = [x + bar_width for x in r2]
r4 = [x + bar_width for x in r3]

# 创建柱状图
plt.bar(r1, y_total, color='blue', width=bar_width, edgecolor='grey', label='总数')
plt.bar(r2, y_gold, color='gold', width=bar_width, edgecolor='grey', label='金牌')
plt.bar(r3, y_silver, color='silver', width=bar_width, edgecolor='grey', label='银牌')
plt.bar(r4, y_bronze, color='brown', width=bar_width, edgecolor='grey', label='铜牌')

# 添加标签
plt.xlabel('时期', fontweight='bold')
plt.ylabel('平均奖牌数', fontweight='bold')
plt.title('不同阶段中国女排平均奖牌数对比（含郎平执教期间）', fontsize=14, fontweight='bold')
plt.xticks([r + bar_width for r in range(len(y_total))], x, fontproperties="SimHei")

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
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\郎平执教中国女排.png')

# Show the plot
plt.show()
