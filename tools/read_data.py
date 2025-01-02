import configparser
import yaml
import os
import logging


# 创建日志日志
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())
logger.addHandler(logging.FileHandler('../output/logs/logs.log',encoding='utf-8'))


class ReaderData:
    """
    用于读取和解析INI和YAML格式配置文件的类。
    ini_path (str): INI配置文件的路径。
    yaml_path (str): YAML配置文件的路径。
    ini_data (dict): 读取并解析后的INI配置文件数据。
    yaml_data (dict): 读取并解析后的YAML配置文件数据。
    """

    def __init__(self, ini_path=None, yaml_path=None):
        """
        初始化ConfigReader对象，可选地读取INI和YAML配置文件。

        Parameters:
            ini_path (str, optional): INI配置文件的路径。默认为None。
            yaml_path (str, optional): YAML配置文件的路径。默认为None。
        """

        self.ini_data = None
        self.yaml_data = None

        if ini_path:
            self.read_ini(ini_path)
        if yaml_path:
            self.read_yaml(yaml_path)

    def read_ini(self, ini_path):
        """
        configparser 模块读取文件未指定编码格式，需手动指定
        读取并解析INI配置文件。
        Parameters:
            ini_path (str): INI配置文件的路径。
        """
        try:
            parser = configparser.ConfigParser()
            # configparser模块读取文件未指定编码格式，需手动指定
            parser.read(ini_path,encoding='utf-8')
            if parser.sections():
                self.ini_data = {section: dict(parser.items(section)) for section in parser.sections()}
            else:
                logger.warning(f"无效值: {ini_path}")
        except (FileNotFoundError, PermissionError) as e:
            logger.error(f"无法读取文件 {ini_path}: {e}")

    def read_yaml(self, yaml_path):
        """
        读取并解析YAML配置文件。
        Parameters:
            yaml_path (str): YAML配置文件的路径。
        """
        try:
            if os.path.exists(yaml_path):  # 打开前检查文件是否存在
                with open(yaml_path, 'r',encoding='utf-8') as file:
                    self.yaml_data = yaml.safe_load(file)
                    # return self.yaml_data
            else:
                logger.warning(f"{yaml_path} 不存在.")
        except PermissionError:
            logger.error(f"读取 {yaml_path} 时权限被拒绝.")
        except Exception as e:
            logger.error(f"读取 {yaml_path} 时发生未知错误: {e}")





if __name__ == "__main__":
    from config.config import login_success_data, login_false_data

    print(login_success_data)
    list1 = login_success_data[0].keys()
    print(list1)

    print(login_false_data[1].get('expected_error'))
    for x in login_success_data:
        a,b,c,d = x.values()
        print(a,b,c,d)
