#绘制奖牌折线图
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False


#读取文件summerOly_medal_counts.csv
df = pd.read_csv('F:\\we will study\\2025年机器学习\\Data\\summerOly_medal_counts.csv')

#将所有\xa0去掉
# df['NOC'] = df['NOC'].str.replace('\xa0','')
#新建一个set，去重存储所有NOC的值，同时如果尾部有/xa0，去掉
NOC= set(df['NOC'])
print(NOC)
# 读取文件predicted.csv
df_predicted = pd.read_csv('F:\\we will study\\2025年机器学习\\Data\\predicted.csv')

# 合并两个数据集
df_combined = pd.concat([df, df_predicted])

# 以Year为X轴 2000-2028年的Gold Silver Bronze Total数据分别绘制折线图，并保存为png文件
for noc in NOC:
    # 筛选出NOC为noc的数据，并且Year在2000-2028之间
    noc_data = df_combined[(df_combined['NOC'] == noc) & (df_combined['Year'] >= 2000) & (df_combined['Year'] <= 2028)]
    # 绘制折线图，并设置中文图例
    columns_zh = {'Gold': '金牌', 'Silver': '银牌', 'Bronze': '铜牌', 'Total': '总数'}
    noc_data_zh = noc_data.rename(columns=columns_zh)
    ax = noc_data_zh.plot(x='Year', y=['金牌', '银牌', '铜牌', '总数'], kind='line')
    # 设置标题和标签（使用中文）
        # 分类对应的中文名称
    noc_chinese = {
        'Saudi Arabia': '沙特阿拉伯',
        'Afghanistan': '阿富汗',
        'China': '中国',
        'United States': '美国',
        'Uganda': '乌干达',
        'ROC': '俄罗斯奥委会',
        'Grenada': '格林纳达',
        'Singapore': '新加坡',
        'Philippines': '菲律宾',
    }
    title_noc = noc_chinese.get(noc, noc)
    plt.title(f'{title_noc} 奖牌数（包含预测数据）')
    ax.set_xlabel('年份')
    ax.set_ylabel('奖牌数')
    # 设置x轴刻度
    ax.set_xticks([2000, 2004, 2008, 2012, 2016, 2020, 2024, 2028])
    # 在图上标注具体的数字
    for line in ax.get_lines():
        for x, y in zip(line.get_xdata(), line.get_ydata()):
            if pd.isna(y):
                y = 0
            ax.annotate(f'{y}', xy=(x, y), textcoords='offset points', xytext=(0, 5), ha='center')
    # 设置x轴刻度，即使没有值也保持
    ax.set_xticks([2000, 2004, 2008, 2012, 2016, 2020, 2024, 2028])
    ax.set_xticklabels([2000, 2004, 2008, 2012, 2016, 2020, 2024, 2028])
    # 保存为png文件
    plt.savefig(f'F:\\we will study\\2025年机器学习\\Data\\pic3\\{noc}.png')
    plt.close()
