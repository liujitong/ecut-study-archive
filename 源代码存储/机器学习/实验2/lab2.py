import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False  # 使用普通减号代替 Unicode 减号

# 读取Iris数据集（假设文件名为iris.csv且没有列名）
data = pd.read_csv('F:\\正在学习的课程\\机器学习\\机器学习实验2\\iris.csv', header=None)

# 手动添加列名
data.columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']

# 数据预处理
# 假设最后一列'species'的值是'Iris-setosa', 'Iris-versicolor', 'Iris-virginica'
X = data[['sepal_length', 'sepal_width', 'petal_length', 'petal_width']].values
y = (data['species'] == 'Iris-setosa').astype(int)  # 将类别二值化（0: 其他类, 1: Iris-setosa）

# 数据标准化
scaler = StandardScaler()
X = scaler.fit_transform(X)

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 参数设置
var = 0.02
epoch = 100
batch = 32
lmbd = 0.1  # 正则化参数
eta = 0.01  # 学习率

# 初始化权重
w = np.random.default_rng().normal(scale=var, size=X_train.shape[1])

# 存储变化轨迹
w_history = []
mu_history = []
g_history = []

# 迭代优化
for i in range(epoch):
    for j in range(int(np.ceil(X_train.shape[0] / batch))):
        start_idx = j * batch
        end_idx = min((j + 1) * batch, X_train.shape[0])
        x1 = X_train[start_idx:end_idx, :]
        y1 = y_train[start_idx:end_idx]
        
        # 计算预测概率 mu
        z = x1 @ w
        mu = 1 / (1 + np.exp(-z))
        
        # 计算梯度 g
        g = x1.T @ (mu - y1) / batch + lmbd * w
        
        # 更新权重
        w = w - eta * g
    
    # 存储历史记录
    w_history.append(w.copy())
    mu_history.append(mu.mean())  # 记录每个 epoch 的平均 mu 值
    g_history.append(np.linalg.norm(g))  # 记录梯度的范数

# 可视化
plt.figure(figsize=(12, 8))

# 权重变化
plt.subplot(2, 2, 1)
plt.plot(np.array(w_history))
plt.title("权重变化")
plt.xlabel("迭代次数 (Epoch)")
plt.ylabel("权重值 (Weight)")
plt.legend([f"w[{i}]" for i in range(len(w))], loc="upper right")

# 预测概率 mu 的变化
plt.subplot(2, 2, 2)
plt.plot(mu_history)
plt.title("预测概率 mu 的变化")
plt.xlabel("迭代次数 (Epoch)")
plt.ylabel("平均 mu 值")

# 梯度范数的变化
plt.subplot(2, 2, 3)
plt.plot(g_history)
plt.title("梯度范数的变化")
plt.xlabel("迭代次数 (Epoch)")
plt.ylabel("梯度范数 (Norm of Gradient)")

# 最终权重分布
plt.subplot(2, 2, 4)
plt.bar(range(len(w)), w)
plt.title("最终权重分布")
plt.xlabel("权重索引")
plt.ylabel("权重值")

plt.tight_layout()
plt.show()

# 测试集上的准确率
z_test = X_test @ w
mu_test = 1 / (1 + np.exp(-z_test))
predictions = (mu_test >= 0.5).astype(int)
accuracy = np.mean(predictions == y_test)
print(f"测试集上的准确率: {accuracy:.2f}")