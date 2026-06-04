# excel回货数量处理
import pandas as pd

# 指定Excel文件路径
file_path = r'C:\Users\Administrator\Desktop\A012采购单1.xlsx'


def match_sku():
    # 读取sheet1及sheet6页数据，按sheet页签名称分别创建字典数据
    sheets = {}
    for sheet_name in ['产品信息', '回货']:
        sheets[sheet_name] = pd.read_excel(file_path, sheet_name=sheet_name)
        # print(f"已读取 {sheet_name} 页数据")
        # print(sheets[sheet_name])

    for index, row in sheets['回货'].iterrows():
        sku = row['SKU']
        matched_rows = sheets['产品信息'][sheets['产品信息']['SKU'] == sku]
        # 统计sku数量
        count = matched_rows.shape[0]
        print(f"已匹配到 {count} 个 {sku} 数据")


if __name__ == '__main__':
    print("开始处理Excel文件...")
    match_sku()
    print("处理完成！")
