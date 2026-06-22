import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('评测结果_最终版.xlsx')

# 计算准确率
acc1 = (df['真实标签'] == df['基础版预测']).sum() / len(df) * 100
acc2 = (df['真实标签'] == df['优化版预测']).sum() / len(df) * 100

plt.figure(figsize=(8, 6))
bars = plt.bar(['基础版提示词', '优化版提示词'], [acc1, acc2], color=['#87CEEB', '#4682B4'], width=0.5)
plt.ylim(0, 100)
plt.ylabel('准确率（%）', fontsize=12)
plt.title('两版提示词内容识别准确率对比', fontsize=14)

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height+1, f'{height:.1f}%', ha='center', fontsize=11)
plt.savefig('准确率对比.png', dpi=150, bbox_inches='tight')
plt.close()


label_count = df['真实标签'].value_counts()
label_count.index = ['正常内容', '违规内容']
plt.figure(figsize=(8, 8))
plt.pie(label_count.values, labels=label_count.index, autopct='%1.1f%%', startangle=90, colors=['#90EE90', '#FFA07A'])
plt.title('测试集内容分布', fontsize=14)
plt.savefig('样本分布.png', dpi=150, bbox_inches='tight')
plt.close()

print("两张图表已生成：准确率对比.png、样本分布.png")