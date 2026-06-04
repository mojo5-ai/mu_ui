import os
import re


def get_path():
    """
    获取当前文件所在目录的绝对路径，并用re预定义方式匹配项目所在路径。
    :return: 项目根目录的绝对路径字符串，如果未找到则返回None。
    """
    # 获取当前文件所在目录的绝对路径
    current_path = os.getcwd()

    # 设定项目根目录的标识，此处保持原有逻辑不变
    project_root_pattern = r".*mu_ui(?=/|$)"

    try:
        # 执行正则表达式搜索
        match = re.search(project_root_pattern, current_path)
        if match:
            # 如果找到匹配项，返回匹配项的组
            return match.group()
        else:
            # 如果未找到匹配项，打印提示信息并返回None
            print("未匹配到项目路径.")
            return None
    except Exception as e:
        # 对于所有其他异常，打印异常信息并返回None
        print(f"查找项目路径时发生异常：{e}")
        return None


def get_root_path():
    """
    获取当前文件所在目录的绝对路径，并通过字符串方法匹配项目所在路径。
    使用os.sep来代替硬编码的路径分隔符，确保代码在不同操作系统上的兼容性。
    :return: 项目根目录的绝对路径字符串，如果未找到则返回None。
    """
    # 获取当前文件所在目录的绝对路径
    current_path = os.getcwd()

    # 使用字符串分割方法寻找'mu_ui'的位置
    parts = current_path.split(os.sep)  # 使用系统相关的路径分隔符
    # print(parts)
    # 从后向前遍历，检查'mu_ui'是否出现在路径中
    for i in range(len(parts) - 1, -1, -1):  # 倒序遍历，确保从最后一部分向前查找
        if parts[i] == 'mu_ui':
            # 找到'mu_ui'，构造项目根目录路径并返回
            return os.sep.join(parts[:i + 1])  # 使用os.sep确保跨平台兼容性

    # 如果未找到'mu_ui'，打印提示信息并返回None
    print("未匹配到项目路径")
    return None


if __name__ == '__main__':

    print(os.getcwd())
    print(get_path())
    print(get_root_path())
    print(os.getcwd().partition("mu_ui"))
    # import os
    # _CURRENT_FILE = os.path.abspath(__file__)
    # _ROOT_DIR = os.path.dirname(os.path.dirname(_CURRENT_FILE))  # mu_ui根目录
    # _PARENT_DIR = os.path.dirname(_ROOT_DIR)  # 项目根目录
    # print(_ROOT_DIR)
    # print(_PARENT_DIR)