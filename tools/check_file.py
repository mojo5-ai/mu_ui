import os

# 检查文件是否存在
if os.path.exists('test'):
    print(f"文件存在: test")
    print(f"文件大小: {os.path.getsize('test')} 字节")
    
    # 读取文件内容
    with open('test', 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    print(f"文件内容长度: {len(content)} 字符")
    print("文件前1000个字符:")
    print(content[:1000])
else:
    print("文件不存在: test")
