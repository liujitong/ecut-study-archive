import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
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

#采用回归分析的方法拟合郎平两次执教是否有增加奖牌数量的趋势

# 设置x轴标签
x = ['1980-1994', '1995-2000（郎平执教）', '2001-2012', '2013-2024（郎平执教）']
# Set y-axis data for total medals, gold, silver, and bronze
y_total = [medal_1980_1994, medal_1995_2000, medal_2001_2012, medal_2013_2024]
y_gold = [meadl_gold_1980_1994, meadl_gold_1995_2000, meadl_gold_2001_2012, meadl_gold_2013_2024]
y_silver = [meadl_sliver_1980_1994, meadl_sliver_1995_2000, meadl_sliver_2001_2012, meadl_sliver_2013_2024]
y_bronze = [meadl_bronze_1980_1994, meadl_bronze_1995_2000, meadl_bronze_2001_2012, meadl_bronze_2013_2024]
def func(x, a, b):
    return a * x + b

# Use curve_fit to fit the data
popt_total, pcov_total = curve_fit(func, np.arange(len(y_total)), y_total)
popt_gold, pcov_gold = curve_fit(func, np.arange(len(y_gold)), y_gold)
popt_silver, pcov_silver = curve_fit(func, np.arange(len(y_silver)), y_silver)
popt_bronze, pcov_bronze = curve_fit(func, np.arange(len(y_bronze)), y_bronze)

# 绘制数据
plt.figure(figsize=(10, 6))
plt.plot(np.arange(len(y_total)), func(np.arange(len(y_total)), *popt_total), 'r-', linewidth=2.5, label='总奖牌拟合: y = {:.2f}x + {:.2f}'.format(*popt_total), zorder=5)
plt.plot(np.arange(len(y_gold)), func(np.arange(len(y_gold)), *popt_gold), 'g-', linewidth=2.5, label='金牌拟合: y = {:.2f}x + {:.2f}'.format(*popt_gold), zorder=5)
plt.plot(np.arange(len(y_silver)), func(np.arange(len(y_silver)), *popt_silver), 'b-', linewidth=2.5, label='银牌拟合: y = {:.2f}x + {:.2f}'.format(*popt_silver), zorder=5)
plt.plot(np.arange(len(y_bronze)), func(np.arange(len(y_bronze)), *popt_bronze), 'y-', linewidth=2.5, label='铜牌拟合: y = {:.2f}x + {:.2f}'.format(*popt_bronze), zorder=5)

# 绘制柱状图
bar_width = 0.2
index = np.arange(len(x))
plt.bar(index, y_total, bar_width, color='lightblue', edgecolor='grey', label='总奖牌', zorder=3)
plt.bar(index + bar_width, y_gold, bar_width, color='lightgoldenrodyellow', edgecolor='grey', label='金牌', zorder=3)
plt.bar(index + 2 * bar_width, y_silver, bar_width, color='lightgrey', edgecolor='grey', label='银牌', zorder=3)
plt.bar(index + 3 * bar_width, y_bronze, bar_width, color='wheat', edgecolor='grey', label='铜牌', zorder=3)

# 设置x轴标签和标题
plt.xlabel('时期')
plt.ylabel('平均奖牌数')
plt.title('中国在不同时期获得的平均奖牌数')
plt.xticks(index + 1.5 * bar_width, x)
plt.legend()
# 保存图片
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\中国不同时期平均奖牌数(nihe).png')

plt.show()

# Print the fit parameters
print(f'Total: a={popt_total[0]:.2f}, b={popt_total[1]:.2f}')
print(f'Gold: a={popt_gold[0]:.2f}, b={popt_gold[1]:.2f}')
print(f'Silver: a={popt_silver[0]:.2f}, b={popt_silver[1]:.2f}')
print(f'Bronze: a={popt_bronze[0]:.2f}, b={popt_bronze[1]:.2f}')

