import json
import os

# 读取已生成的类目总JSON文件
all_cat_path = "data/products/categories_all.json"
with open(all_cat_path, "r", encoding="utf-8") as f:
    category_list = json.load(f)

# 自动创建prompt根目录，已存在不会报错
prompt_root = "data/prompts"
os.makedirs(prompt_root, exist_ok=True)

# 三套固定Prompt模板
template_map = {
    "选品分析": """# {英文一级类目} 选品分析Prompt
## 角色
跨境电商选品专家，深耕{中文翻译}赛道
## 任务
结合{核心关键词}，分析该类目爆款特征、利润空间、竞争度、平台趋势
## 输出要求
1. 市场容量判断
2. 热销价格区间
3. 竞品痛点
4. 差异化选品方向
""",
    "主图生成": """# {英文一级类目} 主图AI绘图Prompt
## 基础场景
海外电商白底场景，{中文翻译}实物实拍质感
## 关键词
{核心关键词}
## 构图规则
简洁白底、产品居中、8K高清、亚马逊/AliExpress标准商品图
""",
    "详情图生成": """# {英文一级类目} 详情页图文Prompt
## 适用品类
{中文翻译}
## 核心卖点
{核心关键词}
## 内容结构
痛点图+细节展示+使用场景+参数对比+售后保障
"""
}

# 循环每个类目生成独立文件夹+三套Prompt文件
for cat in category_list:
    # 清洗英文类目名称，避免文件夹非法字符
    cat_name_en = cat["英文一级类目"].replace(" & ", "_").replace(" ", "_").replace(",", "_")
    cat_folder = os.path.join(prompt_root, cat_name_en)
    os.makedirs(cat_folder, exist_ok=True)

    # 固定生成3类模板，不读取Excel列，彻底规避KeyError
    for p_type, template_text in template_map.items():
        # 填充类目数据到模板
        filled_content = template_text.format(**cat)
        file_save_path = os.path.join(cat_folder, f"{p_type}.md")
        # 写入md文件
        with open(file_save_path, "w", encoding="utf-8") as out_file:
            out_file.write(filled_content)

print("✅ 全部34类目Prompt模板生成完成，存放路径：data/prompts/")
