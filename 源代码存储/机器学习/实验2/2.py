import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False  # 使用普通减号代替 Unicode 减号

# 参数设置
var = 0.02
epoch = 10
batch = 32
lmbd = 0.1
eta = 0.01
rou = 0.9
epsilon = 1e-8

# 数据生成 (示例数据)
rng = np.random.default_rng(42)
x = rng.normal(size=(100, 5))  # 100个样本，5个特征
y = rng.normal(size=(100,))   # 目标值
w = rng.normal(scale=var, size=x.shape[1])
s = np.zeros(x.shape[1])

# 存储变化轨迹
w_history = []
g_history = []
s_history = []

# 迭代优化
for i in range(epoch):
    for j in range(int(x.shape[0] / batch)):
        x1 = x[j * batch:(j + 1) * batch, :]
        y1 = y[j * batch:(j + 1) * batch]
        
        # 计算梯度
        g = -2 * x1.T @ (y1 - x1 @ w) / batch + 2 * lmbd * w
        
        # 自适应学习率更新
        s = rou * s + (1 - rou) * g**2
        w = w - eta / (np.sqrt(s) + epsilon) * g
    
    # 存储历史记录
    w_history.append(w.copy())
    g_history.append(g.copy())
    s_history.append(s.copy())

# 可视化
plt.figure(figsize=(12, 6))
plt.suptitle("岭回归 - 学习率自适应", y=0.98)
# 绘制权重变化轨迹
plt.subplot(1, 3, 1)
plt.plot(np.array(w_history))
plt.title("权重变化轨迹")
plt.xlabel("迭代轮次")
plt.ylabel("权重值")

# 绘制梯度变化轨迹
plt.subplot(1, 3, 2)
plt.plot(np.array(g_history))
plt.title("梯度变化轨迹")
plt.xlabel("迭代轮次")
plt.ylabel("梯度值")

# 绘制自适应学习率变化轨迹
plt.subplot(1, 3, 3)
plt.plot(np.array(s_history))
plt.title("自适应学习率变化轨迹")
plt.xlabel("迭代轮次")
plt.ylabel("S值")

plt.tight_layout()
plt.show()