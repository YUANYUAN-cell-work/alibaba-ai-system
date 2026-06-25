import pandas as pd
import json
import os

# 读取Excel数据源
df = pd.read_excel("data/raw/34_categories.xlsx")
all_category_data = df.to_dict(orient="records")

# 创建总类目JSON存放目录
os.makedirs("data/products", exist_ok=True)
# 输出全部类目总文件
with open("data/products/categories_all.json", "w", encoding="utf-8") as f:
    json.dump(all_category_data, f, ensure_ascii=False, indent=2)

# 按【英文一级类目】拆分每个类目独立文件夹
for item in all_category_data:
    # 匹配真实表头：英文一级类目
    cat_name = item["英文一级类目"].replace(" & ", "_").replace(" ", "_").replace(",", "_")
    cat_dir = f"data/products/{cat_name}"
    os.makedirs(cat_dir, exist_ok=True)
    # 单类目信息写入json
    with open(f"{cat_dir}/info.json", "w", encoding="utf-8") as sub_f:
        json.dump(item, sub_f, ensure_ascii=False, indent=2)

print("✅ Excel转换完成，已生成全局JSON与34个类目配置文件夹")
