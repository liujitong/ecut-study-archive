# 绘制奖牌折线图
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# 设置中文字体（如微软雅黑）
matplotlib.rcParams['font.sans-serif'] = ['Microsoft YaHei']
matplotlib.rcParams['axes.unicode_minus'] = False

# 读取文件summerOly_programs.csv
df = pd.read_csv('F:\\we will study\\2025年机器学习\\Data\\cleaned_summerOly_programs.csv')

# 找到所有的列名
print(df.columns)

# 找到所有年份列
year_columns = [col for col in df.columns if col.isdigit()]

# 打印所有年份列
print(year_columns)

# 找出各年份中缺失值和所有非数值异常值
missing_values = df[year_columns].isnull().sum()
print(missing_values)

non_numeric_values = df[year_columns].applymap(lambda x: pd.isnull(pd.to_numeric(x, errors='coerce')))
print(non_numeric_values)
non_numeric_values = non_numeric_values.sum()
print(non_numeric_values)

combined_values = pd.DataFrame({
  '缺失值': missing_values,
  '非数值异常值': non_numeric_values
})

# 绘制缺失值和非数值异常值的柱状图
fig, ax = plt.subplots(figsize=(12, 6))
combined_values.plot(kind='bar', ax=ax, color=['skyblue', 'lightgreen'])
ax.set_title('处理后各年份缺失值与非数值异常值统计')
ax.set_ylabel('数量')
ax.legend(title='值类型', labels=['缺失值', '非数值异常值'])
plt.xticks(rotation=45)
ax.set_ylim(0, ax.get_ylim()[1])

# 标注每个柱状图上的值
for p in ax.patches:
    height = p.get_height()
    ax.annotate(str(int(height)), (p.get_x() + p.get_width() / 2., height),
                ha='center', va='bottom')
plt.tight_layout()
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\各年份缺失值与非数值异常值统计.png')
plt.show()
