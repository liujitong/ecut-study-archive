# 绘制奖牌折线图
import pandas as pd
import itertools
import matplotlib.pyplot as plt

# 读取文件summerOly_medal_counts.csv
df = pd.read_csv('F:\\we will study\\2025年机器学习\\Data\\summerOly_medal_counts.csv')

# 新建一个set，去重存储所有NOC的值
NOC = set(df['NOC'])
print(NOC)

# 如果这个NOC在2000年之后的数据中没有出现过，就删除
for noc in NOC:
  if len(df[df['NOC'] == noc]) == 0:
    df = df[df['NOC'] != noc]
    print(noc)
    continue
  if noc.endswith('\xa0'):
    df['NOC'] = df['NOC'].str.replace(noc, noc[:-1])
    print(noc)
    continue

# 分类按照“参赛率<=50%”、“参赛率>50%”、“参赛时所得奖牌数<=本次奥运会所有奖牌平均数”、“参赛时所得奖牌数>本次奥运会所有奖牌平均数”四个指标给所有曾参赛的国家分类

# 步骤：筛选出2000年以后的数据
df = df[df['Year'] >= 2000]

# 步骤：计算每年奖牌总数
medal_counts = df.groupby('Year')[['Total']].sum()

# 计算奖牌总数/NOC的数量代表奖牌平均值
avg_medal_counts = medal_counts / len(NOC)

# 把7届奥运会的奖牌平均值再次求平均值
avg_medal_counts = avg_medal_counts.mean().values[0]

# 计算每个NOC的参赛次数
participation_counts = df['NOC'].value_counts()

# 计算每个NOC的参赛率
participation_rates = participation_counts / 7

# 计算每个NOC的奖牌数
medal_counts_by_NOC = df.groupby('NOC')[['Total']].sum()

# 进行分类
# 参赛率<=50%
low_participation_NOCs = participation_rates[participation_rates <= 0.5].index

# 参赛率>50%
high_participation_NOCs = participation_rates[participation_rates > 0.5].index

# 参赛时所得奖牌数<=本次奥运会所有奖牌平均数
low_medal_NOCs = medal_counts_by_NOC[medal_counts_by_NOC['Total'] <= avg_medal_counts].index

# 参赛时所得奖牌数>本次奥运会所有奖牌平均数
high_medal_NOCs = medal_counts_by_NOC[medal_counts_by_NOC['Total'] > avg_medal_counts].index

# 计算交集并创建DataFrame存储分类结果
classification_df = pd.DataFrame({
  '参赛率<=50% 奖牌数<=平均值': [', '.join(set(low_participation_NOCs) & set(low_medal_NOCs))],
  '参赛率<=50% 奖牌数>平均值': [', '.join(set(low_participation_NOCs) & set(high_medal_NOCs))],
  '参赛率>50% 奖牌数<=平均值': [', '.join(set(high_participation_NOCs) & set(low_medal_NOCs))],
  '参赛率>50% 奖牌数>平均值': [', '.join(set(high_participation_NOCs) & set(high_medal_NOCs))]
})

# 输出到CSV文件
# 输出为Excel文件
classification_df.to_excel('F:\\we will study\\2025年机器学习\\Data\\classification_results.xlsx', index=False)

# 或输出为txt文件（以制表符分隔）
classification_df.to_csv('F:\\we will study\\2025年机器学习\\Data\\classification_results.txt', sep='\t', index=False)
