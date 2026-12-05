import pandas as pd
import os
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.arima.model import ARIMA
import numpy as np
import matplotlib.pyplot as plt

# 读取 CSV 数据
baseDir = 'F:\\we will study\\2025年机器学习\\Data\\'
medals = pd.read_csv(os.path.join(baseDir, 'summerOly_medal_counts.csv'), encoding='utf-8', low_memory=False)

## 数据预处理
medals['NOC'] = medals['NOC'].str.strip() # medals 去除 NOC 字段前后的空格
medals = medals[medals['Year'] >= 2000]

#将所有\xa0去掉
# medals['NOC'] = medals['NOC'].str.replace('\xa0','')
#新建一个set，去重存储所有NOC的值，同时如果尾部有/xa0，去掉
NOC= set(medals['NOC'])
print(NOC)
# NOC只保留2000年以后的数据


# 创建一个空的 DataFrame 来存储预测结果
predictions = pd.DataFrame(columns=['NOC', 'Gold', 'Silver', 'Bronze', 'Total', 'Year'])

# 对每一个 NOC 进行 ARIMA 模型预测
for noc in NOC:
  medals_noc = medals[medals['NOC'] == noc]
  prediction_row = {'NOC': noc, 'Gold': None, 'Silver': None, 'Bronze': None, 'Total': None, 'Year': 2028}
  for column in ['Gold', 'Silver', 'Bronze', 'Total']:
    if column in medals_noc.columns:
      data = medals_noc[column].to_numpy()
      if len(data) > 1:  # 确保数据长度大于1
        if np.all(data == data[0]):
          print(f"NOC: {noc}, Column: {column} 数据是常数，跳过平稳性检验")
          continue
        else:
          if len(data) > 3:  # 确保数据长度大于3
            result = adfuller(data)
            # 平稳性检验
            print(f"NOC: {noc}, Column: {column}")
            print("ADF Statistic:", result[0])
            print("p-value:", result[1])
            if result[1] < 0.05:
              print("数据是平稳的")
              data_diff = data
            else:
              print("数据是非平稳的，需要进行差分")
              data_diff = np.diff(data)
              if len(data_diff) > 3:  # 确保差分后数据长度大于3
                result = adfuller(data_diff)
                print("差分后 ADF Statistic:", result[0])
                print("差分后 p-value:", result[1])
              else:
                print(f"NOC: {noc}, Column: {column} 差分后数据长度不足，无法进行 ADF 检验")
                continue
          else:
            print(f"NOC: {noc}, Column: {column} 数据长度不足，无法进行 ADF 检验")
            continue

        # 定义 ARIMA 模型 (p=1, d=1, q=1)
        model = ARIMA(data, order=(1, 1, 1))
        model_fit = model.fit()
        # 打印模型摘要
        print(model_fit.summary())
        # 预测未来 1 个时间步
        forecast = model_fit.forecast(steps=1)
        # 将差分预测值还原到原始数据
        forecast = forecast + data[-1]
        print(f"预测结果 ({column}):", forecast)
        prediction_row[column] = forecast[0]
      else:
        print(f"NOC: {noc}, Column: {column} 数据长度不足，无法进行 ARIMA 模型预测")
    else:
      print(f"NOC: {noc} 没有 '{column}' 列，无法进行 ARIMA 模型预测")
  
  # 将预测结果添加到 DataFrame
  predictions = pd.concat([predictions, pd.DataFrame([prediction_row])], ignore_index=True)

# 将 NOC 列排除在外进行数值处理
predictions.iloc[:, 1:] = predictions.iloc[:, 1:].fillna(0).infer_objects().applymap(lambda x: max(x, 0)).astype(int)

#数值简单取整 

# 将预测结果保存到 CSV 文件
predictions.to_csv('F:\\we will study\\2025年机器学习\\Data\\predicted.csv', index=False, encoding='utf-8')

#部分国家