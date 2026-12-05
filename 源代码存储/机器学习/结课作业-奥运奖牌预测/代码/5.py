import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签

# 导入summerOly_medal_counts.csv
df = pd.read_csv('F:\\we will study\\2025年机器学习\\Data\\summerOly_medal_counts.csv')

# 数据预处理
df['NOC'] = df['NOC'].str.replace('\xa0', '')
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

# 分析美国在1995-2004年、2005-2008年（郎平执教美国）、2019-2024年的奖牌平均数量

# 筛选美国数据
us_data = df[(df['NOC'] == 'United States') & (df['Year'] >= 1995) & (df['Year'] <= 2024)]

# 计算1995-2004年平均奖牌数
medal_1995_2004 = us_data[(us_data['Year'] >= 1995) & (us_data['Year'] <= 2004)][['Gold', 'Silver', 'Bronze']].mean().sum()
medal_gold_1995_2004 = us_data[(us_data['Year'] >= 1995) & (us_data['Year'] <= 2004)][['Gold']].mean().sum()
medal_silver_1995_2004 = us_data[(us_data['Year'] >= 1995) & (us_data['Year'] <= 2004)][['Silver']].mean().sum()
medal_bronze_1995_2004 = us_data[(us_data['Year'] >= 1995) & (us_data['Year'] <= 2004)][['Bronze']].mean().sum()

# 计算2005-2008年平均奖牌数
medal_2005_2008 = us_data[(us_data['Year'] >= 2005) & (us_data['Year'] <= 2008)][['Gold', 'Silver', 'Bronze']].mean().sum()
medal_gold_2005_2008 = us_data[(us_data['Year'] >= 2005) & (us_data['Year'] <= 2008)][['Gold']].mean().sum()
medal_silver_2005_2008 = us_data[(us_data['Year'] >= 2005) & (us_data['Year'] <= 2008)][['Silver']].mean().sum()
medal_bronze_2005_2008 = us_data[(us_data['Year'] >= 2005) & (us_data['Year'] <= 2008)][['Bronze']].mean().sum()

# 计算2019-2024年平均奖牌数
medal_2019_2024 = us_data[(us_data['Year'] >= 2019) & (us_data['Year'] <= 2024)][['Gold', 'Silver', 'Bronze']].mean().sum()
medal_gold_2019_2024 = us_data[(us_data['Year'] >= 2019) & (us_data['Year'] <= 2024)][['Gold']].mean().sum()
medal_silver_2019_2024 = us_data[(us_data['Year'] >= 2019) & (us_data['Year'] <= 2024)][['Silver']].mean().sum()
medal_bronze_2019_2024 = us_data[(us_data['Year'] >= 2019) & (us_data['Year'] <= 2024)][['Bronze']].mean().sum()

# 回归分析拟合郎平执教是否有增加奖牌数量的趋势

# 设置x轴标签
x = ['1995-2004', '2005-2008（郎平执教美国）', '2019-2024']
# 设置y轴数据
y_total = [medal_1995_2004, medal_2005_2008, medal_2019_2024]
y_gold = [medal_gold_1995_2004, medal_gold_2005_2008, medal_gold_2019_2024]
y_silver = [medal_silver_1995_2004, medal_silver_2005_2008, medal_silver_2019_2024]
y_bronze = [medal_bronze_1995_2004, medal_bronze_2005_2008, medal_bronze_2019_2024]

def func(x, a, b):
    return a * x + b

# 拟合数据
popt_total, pcov_total = curve_fit(func, np.arange(len(y_total)), y_total)
popt_gold, pcov_gold = curve_fit(func, np.arange(len(y_gold)), y_gold)
popt_silver, pcov_silver = curve_fit(func, np.arange(len(y_silver)), y_silver)
popt_bronze, pcov_bronze = curve_fit(func, np.arange(len(y_bronze)), y_bronze)

# 绘图
plt.figure(figsize=(10, 6))
plt.plot(np.arange(len(y_total)), func(np.arange(len(y_total)), *popt_total), 'r-', linewidth=2.5, label='总奖牌拟合: y = {:.2f}x + {:.2f}'.format(*popt_total), zorder=5)
plt.plot(np.arange(len(y_gold)), func(np.arange(len(y_gold)), *popt_gold), 'g-', linewidth=2.5, label='金牌拟合: y = {:.2f}x + {:.2f}'.format(*popt_gold), zorder=5)
plt.plot(np.arange(len(y_silver)), func(np.arange(len(y_silver)), *popt_silver), 'b-', linewidth=2.5, label='银牌拟合: y = {:.2f}x + {:.2f}'.format(*popt_silver), zorder=5)
plt.plot(np.arange(len(y_bronze)), func(np.arange(len(y_bronze)), *popt_bronze), 'y-', linewidth=2.5, label='铜牌拟合: y = {:.2f}x + {:.2f}'.format(*popt_bronze), zorder=5)

# 柱状图
bar_width = 0.2
index = np.arange(len(x))
plt.bar(index, y_total, bar_width, color='lightblue', edgecolor='grey', label='总奖牌', zorder=3)
plt.bar(index + bar_width, y_gold, bar_width, color='lightgoldenrodyellow', edgecolor='grey', label='金牌', zorder=3)
plt.bar(index + 2 * bar_width, y_silver, bar_width, color='lightgrey', edgecolor='grey', label='银牌', zorder=3)
plt.bar(index + 3 * bar_width, y_bronze, bar_width, color='wheat', edgecolor='grey', label='铜牌', zorder=3)

# 设置x轴标签和标题
plt.xlabel('时期')
plt.ylabel('平均奖牌数')
plt.title('美国在不同时期获得的平均奖牌数')
plt.xticks(index + 1.5 * bar_width, x)
plt.legend()
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\美国不同时期平均奖牌数(nihe).png')

plt.show()

# 输出拟合参数
print(f'总奖牌: a={popt_total[0]:.2f}, b={popt_total[1]:.2f}')
print(f'金牌: a={popt_gold[0]:.2f}, b={popt_gold[1]:.2f}')
print(f'银牌: a={popt_silver[0]:.2f}, b={popt_silver[1]:.2f}')
print(f'铜牌: a={popt_bronze[0]:.2f}, b={popt_bronze[1]:.2f}')
