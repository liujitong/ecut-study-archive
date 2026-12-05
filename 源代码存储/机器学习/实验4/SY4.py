import numpy as np
import pandas as pd
import os, re
from PIL import Image
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# 设置中文字体
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False

# 图像切割及特征提取
path = 'F:\\正在学习的课程\\机器学习\\机器学习实验4\\water images\\'

def getImgNames(path=path):
    filenames = os.listdir(path)
    imgNames = []
    for i in filenames:
        if re.findall(r'\d_\d+\.jpg', i) != []:  # Escaped backslash in regex
            imgNames.append(i)
    return imgNames

def Var(data=None):
    x = np.mean((data - data.mean())**3)
    return np.sign(x) * abs(x)**(1/3)

# 处理图像数据
imgNames = getImgNames(path=path)
n = len(imgNames)
data = np.zeros([n, 9])
labels = np.zeros([n], dtype=int)  # 修改为整数类型

for i in range(n):
    img = Image.open(path + imgNames[i])
    M, N = img.size
    img = img.crop((M/2-50, N/2-50, M/2+50, N/2+50))
    r, g, b = img.split()
    rd = np.asarray(r) / 255
    gd = np.asarray(g) / 255
    bd = np.asarray(b) / 255

    data[i, 0] = rd.mean()
    data[i, 1] = gd.mean()
    data[i, 2] = bd.mean()
    data[i, 3] = rd.std()
    data[i, 4] = gd.std()
    data[i, 5] = bd.std()
    data[i, 6] = Var(rd)
    data[i, 7] = Var(gd)
    data[i, 8] = Var(bd)

    labels[i] = int(imgNames[i][0])  # 转换为整数标签

# 数据拆分（分层抽样）
data_tr, data_te, label_tr, label_te = train_test_split(
    data, labels, test_size=0.2, random_state=10, stratify=labels)

# 定义模型列表（包含标准化处理）
models = [
    ('决策树', DecisionTreeClassifier(random_state=5)),
    ('朴素贝叶斯', make_pipeline(StandardScaler(), GaussianNB())),
    ('LDA', make_pipeline(StandardScaler(), LinearDiscriminantAnalysis())),
    ('QDA', make_pipeline(StandardScaler(), QuadraticDiscriminantAnalysis(reg_param=0.1))),
    ('支持向量机', make_pipeline(StandardScaler(), SVC(random_state=5)))
]

# 训练模型并评估
results = []
for name, model in models:
    model.fit(data_tr, label_tr)
    pre_te = model.predict(data_te)
    accuracy = accuracy_score(label_te, pre_te)
    precision = precision_score(label_te, pre_te, average='weighted', zero_division=0)  # Added zero_division to handle undefined precision
    recall = recall_score(label_te, pre_te, average='weighted')
    f1 = f1_score(label_te, pre_te, average='weighted')
    results.append({
        '模型': name,
        '准确率': accuracy,
        '精确率': precision,
        '召回率': recall,
        'F1分数': f1
    })

results_df = pd.DataFrame(results)

# 性能对比可视化
plt.figure(figsize=(12, 6))
results_df.set_index('模型').plot(kind='bar', rot=45)
plt.title('不同模型性能对比')
plt.ylabel('分数')
plt.legend(loc='upper left', bbox_to_anchor=(1, 1))
plt.tight_layout()
plt.show()

# 生成模型对比分析表
print("\n模型性能对比表:")
print(results_df.to_string(index=False))