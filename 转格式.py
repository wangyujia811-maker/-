import pandas as pd

file_path = "test_data.jsonl"
df = pd.read_json(file_path, lines=True)

print("所有字段：", df.columns.tolist())
print(f"共 {len(df)} 条数据")

df.to_csv("数据集_转换后.csv", index=False, encoding="utf-8-sig")
print("转换完成，文件已保存为：数据集_转换后.csv")