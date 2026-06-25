import pandas as pd
df = pd.read_excel("data/raw/34_categories.xlsx")
print("完整表头列表：", df.columns.tolist())
