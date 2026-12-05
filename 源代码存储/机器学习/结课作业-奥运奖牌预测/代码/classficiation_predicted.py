import pandas as pd 
import matplotlib.pyplot as plt


# 在每一个分类中，随机选取四个NOC，读取data/pic目录下的对应图片，显示在一个图中
# 读取图片
basedir = 'F:\\we will study\\2025年机器学习\\Data\\pic3\\'

# 随机选取四个NOC
# 第一分类：Saudi Arabia,, Afghanistan ，参赛率<=50%，参赛时所得奖牌数<=本次奥运会所有奖牌平均数
# 第二分类：China, United States, 参赛率>50%，参赛时所得奖牌数>本次奥运会所有奖牌平均数
# 第三分类：Uganda,, ROC，参赛率<=50%，参赛时所得奖牌数>本次奥运会所有奖牌平均数
# 第四分类：Grenada, Singapore, 参赛率>50%，参赛时所得奖牌数<=本次奥运会所有奖牌平均数

# 设置中文字体为微软雅黑
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 第一分类
fig, axs = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('参赛率≤50%，奖牌数≤平均值 示例NOC', fontsize=14, y=0.9)
fig.text(0.5, 0.8, '沙特阿拉伯 & 阿富汗', ha='center', fontsize=12)
axs[0].imshow(plt.imread(basedir + 'Saudi Arabia.png'))
axs[0].axis('off')
axs[1].imshow(plt.imread(basedir + 'Afghanistan.png'))
axs[1].axis('off')
plt.tight_layout()
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\参赛率小于等于50_奖牌数小于等于平均值_NOC示例p.png')
plt.show()

# 第二分类
fig, axs = plt.subplots(1, 2, figsize=(10, 5))
fig.suptitle('参赛率>50%，奖牌数>平均值 示例NOC', fontsize=14, y=0.9)
fig.text(0.5, 0.8, '中国 & 美国', ha='center', fontsize=12)
axs[0].imshow(plt.imread(basedir + 'China.png'))
axs[0].axis('off')
axs[1].imshow(plt.imread(basedir + 'United States.png'))
axs[1].axis('off')
plt.tight_layout()
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\参赛率大于50_奖牌数大于平均值_NOC示例p.png')
plt.show()

# 第三分类
fig, axs = plt.subplots(1, 2, figsize=(10, 5))
fig.suptitle('参赛率≤50%，奖牌数>平均值 示例NOC', fontsize=14, y=0.9)
fig.text(0.5, 0.8, '乌干达 & 菲律宾', ha='center', fontsize=12)
axs[0].imshow(plt.imread(basedir + 'Uganda.png'))
axs[0].axis('off')
axs[1].imshow(plt.imread(basedir + 'Philippines.png'))
axs[1].axis('off')
plt.tight_layout()
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\参赛率小于等于50_奖牌数大于平均值_NOC示例p.png')
plt.show()

# 第四分类
fig, axs = plt.subplots(1, 2, figsize=(10, 5))
fig.suptitle('参赛率>50%，奖牌数≤平均值 示例NOC', fontsize=14, y=0.9)
fig.text(0.5, 0.8, '格林纳达 & 新加坡', ha='center', fontsize=12)
axs[0].imshow(plt.imread(basedir + 'Grenada.png'))
axs[0].axis('off')
axs[1].imshow(plt.imread(basedir + 'Singapore.png'))
axs[1].axis('off')
plt.tight_layout()
plt.savefig('F:\\we will study\\2025年机器学习\\Data\\参赛率大于50_奖牌数小于等于平均值_NOC示例p.png')
plt.show()
