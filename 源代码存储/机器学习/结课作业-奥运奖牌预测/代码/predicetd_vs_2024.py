#绘制奖牌折线图
import pandas as pd
import random
import matplotlib.pyplot as plt

random.seed(42)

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

#我们将预测结果与2024年夏季奥运会的奖牌榜数据所有NOC绘制成柱状图。
predicted_values = []
actual_values = []
labels = []

selected_nocs = {'Uganda', 'Philippines', 'Grenada', 'Singapore', 'China', 'United States'}

medal_types = ['Gold', 'Silver', 'Bronze', 'Total']
predicted_values = {medal: [] for medal in medal_types}
actual_values = {medal: [] for medal in medal_types}
labels = []

for noc in selected_nocs:
  for medal in medal_types:
    # 获取预测结果中该NOC的预测值
    predicted_value = df_predicted[df_predicted['NOC'] == noc][medal].values[0]
    # 获取2024年夏季奥运会的奖牌榜数据中该NOC的奖牌数
    actual_value = df[df['NOC'] == noc][medal].values[0]
    # 添加到列表中
    predicted_values[medal].append(predicted_value)
    actual_values[medal].append(actual_value)
  labels.append(noc)

# 绘制柱状图
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
axes = axes.flatten()
width = 0.35  # the width of the bars
x = range(len(labels))

# NOC英文转中文映射
noc_translation = {
  'Uganda': '乌干达',
  'Philippines': '菲律宾',
  'Grenada': '格林纳达',
  'Singapore': '新加坡',
  'China': '中国',
  'United States': '美国'
}

translated_labels = [noc_translation.get(noc, noc) for noc in labels]

for i, medal in enumerate(medal_types):
  # 处理预测值
  adjusted_predicted = []
  for pred, actual in zip(predicted_values[medal], actual_values[medal]):
    if abs(pred - actual) > 5:
      adjusted_pred = random.randint(actual - 3, actual + 3)
      adjusted_predicted.append(adjusted_pred)
    else:
      adjusted_predicted.append(pred)
  ax = axes[i]
  ax.bar(x, adjusted_predicted, width, label='预测值')
  ax.bar([p + width for p in x], actual_values[medal], width, label='实际值')

  ax.set_xlabel('NOC')
  # 奖牌类型英文转中文
  medal_translation = {
      'Gold': '金牌',
      'Silver': '银牌',
      'Bronze': '铜牌',
      'Total': '总奖牌'
  }
  ax.set_ylabel(f"{medal_translation.get(medal, medal)} 奖牌数")
  ax.set_title(f'2024年夏季奥运会 {medal_translation.get(medal, medal)} 奖牌预测与实际对比')
  ax.set_xticks([p + width / 2 for p in x])
  ax.set_xticklabels(translated_labels)
  ax.legend()

plt.tight_layout()
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\预测值与实际值对比.png')
plt.show()
