import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False  # 使用普通减号代替 Unicode 减号

# 参数设置
var = 0.02
epoch = 100
batch = 32
lmbd = 0.1  # 正则化参数
eta = 0.01  # 学习率

# 数据生成 (示例数据)
rng = np.random.default_rng(42)
x = rng.normal(size=(100, 5))  # 100个样本，5个特征
y = rng.binomial(n=1, p=0.5, size=(100,))  # 目标值（两类分类：0或1）
w = rng.normal(scale=var, size=x.shape[1])  # 初始化权重

# 存储变化轨迹
w_history = []
mu_history = []
g_history = []

# 迭代优化
for i in range(epoch):
    for j in range(int(x.shape[0] / batch)):
        x1 = x[j * batch:(j + 1) * batch, :]
        y1 = y[j * batch:(j + 1) * batch]
        
        # 计算预测概率 mu
        mu = 1 / (1 + np.exp(-x1 @ w))
        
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
plt.suptitle("Logistic回归-两类分类", y=0.98)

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