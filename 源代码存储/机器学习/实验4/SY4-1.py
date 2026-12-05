import numpy as np
import pandas as pd
import os, re
from PIL import Image
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, GridSearchCV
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

# 图像切割及特征提取（与之前相同）
path = 'F:\\正在学习的课程\\机器学习\\机器学习实验4\\water images\\'

def getImgNames(path=path):
    filenames = os.listdir(path)
    imgNames = []
    for i in filenames:
        if re.findall(r'\d_\d+\.jpg', i) != []:
            imgNames.append(i)
    return imgNames

def Var(data=None):
    x = np.mean((data - data.mean())**3)
    return np.sign(x) * abs(x)**(1/3)

# 处理图像数据（与之前相同）
imgNames = getImgNames(path=path)
n = len(imgNames)
data = np.zeros([n, 9])
labels = np.zeros([n], dtype=int)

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

    labels[i] = int(imgNames[i][0])

# 数据拆分（与之前相同）
data_tr, data_te, label_tr, label_te = train_test_split(
    data, labels, test_size=0.2, random_state=10, stratify=labels)

# 定义更精细的模型参数网格
models = [
    # 决策树（增加更多参数选项）
    (
        '决策树',
        DecisionTreeClassifier(random_state=5),
        {
            'max_depth': [None, 5, 10, 15, 20, 30],
            'min_samples_split': [2, 5, 10, 20],
            'min_samples_leaf': [1, 2, 4],
            'criterion': ['gini', 'entropy'],
            'max_features': ['sqrt', 'log2', None]
        }
    ),
    # 朴素贝叶斯（增加更多参数选项）
    (
        '朴素贝叶斯',
        make_pipeline(StandardScaler(), GaussianNB()),
        {
            'gaussiannb__var_smoothing': np.logspace(-9, -7, 3)  # 使用对数空间搜索
        }
    ),
    # LDA（增加更多参数选项）
    (
        'LDA',
        make_pipeline(StandardScaler(), LinearDiscriminantAnalysis()),
        {
            'lineardiscriminantanalysis__solver': ['svd', 'lsqr', 'eigen'],
            'lineardiscriminantanalysis__shrinkage': [None, 0.1, 0.25, 0.5, 0.75, 1.0]
        }
    ),
    # QDA（增加更多参数选项）
    (
        'QDA',
        make_pipeline(StandardScaler(), QuadraticDiscriminantAnalysis()),
        {
            'quadraticdiscriminantanalysis__reg_param': np.linspace(0, 1, 5)  # 线性空间搜索
        }
    ),
    # 支持向量机（更全面的参数搜索）
    (
        '支持向量机',
        make_pipeline(StandardScaler(), SVC(random_state=5)),
        {
            'svc__C': [0.1, 1, 10, 100],  # 增加更大范围的C值
            'svc__kernel': ['linear', 'rbf', 'poly', 'sigmoid'],
            'svc__gamma': ['scale', 'auto'] + list(np.logspace(-3, 3, 5)),
            'svc__degree': [2, 3, 4],  # 多项式核的次数
            'svc__coef0': [0.0, 0.5, 1.0]  # 多项式/ sigmoid 核的系数
        }
    )
]

# 训练模型并评估（使用更严格的网格搜索）
results = []
for name, model, params in models:
    # 使用网格搜索（增加交叉验证折数）
    grid_search = GridSearchCV(
        model, 
        params, 
        cv=5, 
        scoring='accuracy', 
        n_jobs=-1,  # 并行加速
        verbose=1
    )
    grid_search.fit(data_tr, label_tr)
    
    # 获取最佳模型和参数
    best_model = grid_search.best_estimator_
    best_params = grid_search.best_params_
    
    # 预测和评估
    pre_te = best_model.predict(data_te)
    accuracy = accuracy_score(label_te, pre_te)
    precision = precision_score(label_te, pre_te, average='weighted', zero_division=0)
    recall = recall_score(label_te, pre_te, average='weighted')
    f1 = f1_score(label_te, pre_te, average='weighted')
    
    results.append({
        '模型': name,
        '准确率': accuracy,
        '精确率': precision,
        '召回率': recall,
        'F1分数': f1,
        '最佳参数': best_params
    })

# 转换为DataFrame并显示结果
results_df = pd.DataFrame(results)
results_df['最佳参数'] = results_df['最佳参数'].apply(str)

# 可视化和输出（与之前相同）
plt.figure(figsize=(12, 6))
results_df.set_index('模型')[['准确率', '精确率', '召回率', 'F1分数']].plot(kind='bar', rot=45)
plt.title('不同模型性能对比（增强版参数调优）')
plt.ylabel('分数')
plt.legend(loc='upper left', bbox_to_anchor=(1, 1))
plt.tight_layout()
plt.show()

print("\n模型性能对比表（增强版参数调优后）:")
print(results_df[['模型', '准确率', '精确率', '召回率', 'F1分数', '最佳参数']].to_string(index=False))