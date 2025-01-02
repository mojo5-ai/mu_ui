from importlib.metadata import files

import chardet
from common.paths import CONFIG_DIR, LOGIN_DATA


def detect_file_encoding(filename):
    """
    读取指定路径的文件，使用该文件的编码格式解析 并 转换为元组tuple
    :param filename:
    :return:
    """
    # 检测文件编码
    with open(filename, 'rb') as f:
        raw_data = f.read()
        result = chardet.detect(raw_data)
        encoding = result['encoding']
        print(encoding)

    # 使用检测到的编码打开文件
    with open(filename, 'r', encoding=encoding) as f:
        content = f.read()
        print(content)
    return encoding, content

if __name__ == '__main__':
    # 检测文件编码
    files=detect_file_encoding(CONFIG_DIR)
    files2=detect_file_encoding(LOGIN_DATA)
    files3=detect_file_encoding(r'D:\python_project\mu_ui\test_data\login_data.yaml')
    print(type(files3),type(files2),type(files))
