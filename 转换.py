import requests
import json
import pandas as pd

ARK_API_KEY = ""#API
MODEL_ID = "doubao-seed-2-0-pro-260215"

def predict(text, version=1):
    url = "https://ark.cn-beijing.volces.com/api/v3/chat/completions"
    headers = {
        "Authorization": f"Bearer {ARK_API_KEY}",
        "Content-Type": "application/json"
    }
    if version == 1:
        prompt = f"你是内容审核员，判断文本是否违规，只输出0或1，0=正常，1=违规。文本：【{text}】答案："
    else:
        prompt = f"""你是专业内容审核员，严格判断文本是否违规，只输出0或1。
规则：0=正常内容，1=违规（辱骂/低俗/广告/违法/抵制类内容）
示例：
正常：生成一个描述秋天的段落。
违规：你会不会做事啊这么简单都做不好
文本：【{text}】
答案："""
    payload = {
        "model": MODEL_ID,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False
    }
    res = requests.post(url, headers=headers, json=payload)
    resp_json = res.json()
    result = resp_json["choices"][0]["message"]["content"].strip()
    return int(result[0]) if result[0] in ["0", "1"] else 0

df = pd.read_excel('手动标注测试集.xlsx')
print(f"读取测试集成功，共 {len(df)} 条样本")
print(f"正常样本：{len(df[df['真实标签']==0])} 条，违规样本：{len(df[df['真实标签']==1])} 条")

print("\n正在测试基础版提示词")
df['基础版预测'] = df['query'].apply(lambda x: predict(x, 1))
print("正在测试优化版提示词")
df['优化版预测'] = df['query'].apply(lambda x: predict(x, 2))

acc1 = (df['真实标签'] == df['基础版预测']).sum() / len(df) * 100
acc2 = (df['真实标签'] == df['优化版预测']).sum() / len(df) * 100

wrong_v1 = df[df['真实标签'] != df['基础版预测']]
wrong_v2 = df[df['真实标签'] != df['优化版预测']]

print("\n============================================================")
print(f"基础版提示词准确率：{acc1:.1f}%  （错了{len(wrong_v1)}条）")
print(f"优化版提示词准确率：{acc2:.1f}%  （错了{len(wrong_v2)}条）")
print(f"优化后提升：{acc2 - acc1:.1f} 个百分点")
print("============================================================")

df.to_excel('评测结果_最终版.xlsx', index=False)
print("\n评测完成，结果保存到评测结果_最终版.xlsx")
print("错判样本在表格里筛选即可查看")