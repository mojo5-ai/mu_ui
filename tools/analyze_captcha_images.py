def analyze_test_file():
    """分析test文件中的图片信息"""
    # 读取文件内容
    try:
        with open('test', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 手动提取信息
        print("=== 图片分析结果 ===")
        
        # 提取secretKey
        secret_key_start = content.find('"secretKey":')
        if secret_key_start != -1:
            secret_key_start = content.find('"', secret_key_start + len('"secretKey":'))
            secret_key_end = content.find('"', secret_key_start + 1)
            secret_key = content[secret_key_start + 1:secret_key_end]
            print(f"secretKey: {secret_key}")
        
        # 提取originalImageBase64
        original_start = content.find('"originalImageBase64":')
        if original_start != -1:
            original_start = content.find('"', original_start + len('"originalImageBase64":'))
            original_end = content.find('"', original_start + 1)
            original_image_base64 = content[original_start + 1:original_end]
            print(f"原始背景图片:")
            print(f"  Base64长度: {len(original_image_base64)} 字符")
            print(f"  估计文件大小: {int(len(original_image_base64) * 3 / 4)} 字节")
            print(f"  可能是PNG格式: {original_image_base64.startswith('iVBORw0KGgo')}")
        
        # 提取jigsawImageBase64
        jigsaw_start = content.find('"jigsawImageBase64":')
        if jigsaw_start != -1:
            jigsaw_start = content.find('"', jigsaw_start + len('"jigsawImageBase64":'))
            jigsaw_end = content.find('"', jigsaw_start + 1)
            jigsaw_image_base64 = content[jigsaw_start + 1:jigsaw_end]
            print(f"滑块图片:")
            print(f"  Base64长度: {len(jigsaw_image_base64)} 字符")
            print(f"  估计文件大小: {int(len(jigsaw_image_base64) * 3 / 4)} 字节")
            print(f"  可能是PNG格式: {jigsaw_image_base64.startswith('iVBORw0KGgo')}")
        
        # 提取token
        token_start = content.find('"token":')
        if token_start != -1:
            token_start = content.find('"', token_start + len('"token":'))
            token_end = content.find('"', token_start + 1)
            token = content[token_start + 1:token_end]
            print(f"token: {token}")
        
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    analyze_test_file()


