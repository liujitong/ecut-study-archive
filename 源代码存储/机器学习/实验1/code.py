import pandas as pd
import numpy as np
import seaborn as sns
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import accuracy_score 
import os
import matplotlib.pyplot as plt

# 设置字体为SimHei以显示中文字符
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False  # 确保负号显示正确

# 读取boston_housing数据集
dpath = os.path.dirname(os.path.abspath(__file__)) + "/"
data = pd.read_csv(dpath + "boston_housing.csv", header=0)
print(data.head())
print(data.info())

boston_df = data
sns.set_theme(style="whitegrid")
plt.rcParams['font.sans-serif'] = ['SimHei']

# RM vs MEDV 散点图
plt.figure(figsize=(10, 6))
sns.scatterplot(x='RM', y='MEDV', data=boston_df)
plt.title('RM vs MEDV')
plt.xlabel('平均房间数 (RM)')
plt.ylabel('中位数房价 (MEDV)')
plt.show()

# CHAS 分布柱状图
plt.figure(figsize=(8, 4))
sns.countplot(x='CHAS', data=boston_df)
plt.title('CHAS 分布')
plt.xlabel('是否邻近河流 (CHAS)')
plt.ylabel('数量')
plt.xticks([0, 1], ['否', '是'])
plt.show()

# DIS vs MEDV 平均值折线图
boston_df['DIS_bins'] = pd.cut(boston_df['DIS'], bins=10)
dis_medv_mean = boston_df.groupby('DIS_bins', observed=True)['MEDV'].mean().reset_index()

plt.figure(figsize=(10, 6))
dis_medv_mean['DIS_bins'] = dis_medv_mean['DIS_bins'].astype(str)
sns.lineplot(x='DIS_bins', y='MEDV', data=dis_medv_mean, marker='o')
plt.title('不同DIS的MEDV平均值')
plt.xlabel('到波士顿5个中心商务区的距离 (DIS)')
plt.ylabel('MEDV平均值')
plt.xticks(rotation=45)
plt.show()

# 特征相关性热力图
boston_df_no_bins = boston_df.drop(columns=['DIS_bins'])
corr_matrix = boston_df_no_bins.corr()
plt.figure(figsize=(12, 10))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('特征相关性热力图')
plt.show()

# MEDV 分布直方图
plt.figure(figsize=(10, 6))
sns.histplot(boston_df['MEDV'], bins=30, kde=True)
plt.title('MEDV 分布')
plt.xlabel('中位数房价 (MEDV)')
plt.ylabel('频率')
plt.show()

# RM, LSTAT, PTRATIO 和 MEDV 的成对关系图
sns.pairplot(boston_df[['RM', 'LSTAT', 'PTRATIO', 'MEDV']])
plt.suptitle('RM, LSTAT, PTRATIO 与 MEDV 的成对关系图', y=1.02)
plt.show()

# 构建KNN模型并训练
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import mean_squared_error

# 分离特征和目标变量
X = boston_df.drop('MEDV', axis=1)
y = boston_df['MEDV']

# 特征缩放
X = boston_df.drop(columns=['MEDV', 'DIS_bins'])
scaler = StandardScaler()
X = scaler.fit_transform(X)

# 数据分割
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 设置超参数搜索范围
Ks = range(1, 40)
tuned_parameters = dict(n_neighbors=Ks)

# 生成学习器实例
knn = KNeighborsRegressor()

# 生成GridSearchCV实例
grid = GridSearchCV(knn, tuned_parameters, cv=10, scoring='neg_mean_squared_error', n_jobs=-1)

# 训练，交叉验证对超参数调优
grid.fit(X_train, y_train)

# 获取最佳参数
best_parameter = grid.best_params_['n_neighbors']
print(f"最佳K值: {best_parameter}")

# 获取不同K值对应的均方误差
mse = -grid.cv_results_['mean_test_score']

# 绘制K值与MSE的关系图
plt.figure(figsize=(12, 6))
sns.lineplot(x=Ks, y=mse, marker='o', markerfacecolor='b', markersize=10)
plt.axvline(best_parameter, color='r', ls='--')
plt.title('不同K值对应的均方误差')
plt.xlabel('K')
plt.ylabel('均方误差 (MSE)')
plt.show()