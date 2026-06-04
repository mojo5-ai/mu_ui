"""
数据读取模块

提供配置文件和测试数据的读取功能，支持 INI 和 YAML 格式。

主要功能：
    - INI 配置文件读取（ConfigParser）
    - YAML 测试数据读取（PyYAML）
    - 日志延迟初始化，避免循环依赖
    - 统一的错误处理和日志记录

使用方式：
    # 读取 INI 配置
    reader = ReaderData(ini_path='config.ini')
    chrome_config = reader.ini_data.get('CHROME_CONFIG')

    # 读取 YAML 测试数据
    reader = ReaderData(yaml_path='test_data.yaml')
    test_cases = reader.yaml_data
"""

import configparser
import yaml
import os
import sys
import logging
from typing import Optional, Dict, Any

# 将项目根目录添加到 Python 路径，确保模块导入正确
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


class ReaderData:
    """
    数据读取类

    统一处理 INI 和 YAML 格式的配置文件读取。
    使用延迟日志初始化，避免模块导入时的循环依赖。

    属性：
        ini_data: INI 配置数据字典，格式为 {section: {key: value}}
        yaml_data: YAML 测试数据字典
    """

    # 类级别的日志实例，实现延迟初始化
    _logger: Optional[logging.Logger] = None

    @classmethod
    def _get_logger(cls) -> logging.Logger:
        """
        获取日志记录器实例（日志延迟初始化）

        首次调用时创建日志记录器，后续直接返回已创建的实例。
        使用延迟初始化避免在模块导入时产生循环依赖。

        返回：
            配置完成的 logging.Logger 实例
        """
        if cls._logger is None:
            # 延迟导入 common.paths，避免模块导入时的循环依赖
            from common.paths import LOG_DIR
            cls._logger = logging.getLogger(__name__)
            cls._logger.setLevel(logging.INFO)
            # 添加控制台处理器
            cls._logger.addHandler(logging.StreamHandler())
            # 添加文件处理器
            cls._logger.addHandler(logging.FileHandler(
                os.path.join(LOG_DIR, "logs.log"), encoding='utf-8'))
        return cls._logger

    def __init__(self, ini_path: Optional[str] = None, yaml_path: Optional[str] = None):
        """
        初始化数据读取器

        参数：
            ini_path: INI 配置文件路径，默认为 None
            yaml_path: YAML 数据文件路径，默认为 None

        说明：
            如果提供了文件路径，会立即读取对应的文件内容
        """
        self.ini_data: Optional[Dict[str, Any]] = None
        self.yaml_data: Optional[Dict[str, Any]] = None

        if ini_path:
            self.read_ini(ini_path)
        if yaml_path:
            self.read_yaml(yaml_path)

    def read_ini(self, ini_path: str) -> None:
        """
        读取 INI 配置文件

        使用 ConfigParser 解析 INI 文件，将所有 section 转换为字典。

        参数：
            ini_path: INI 配置文件的绝对路径

        数据格式：
            {
                'section1': {'key1': 'value1', 'key2': 'value2'},
                'section2': {'key3': 'value3'}
            }
        """
        try:
            parser = configparser.ConfigParser()
            parser.read(ini_path, encoding='utf-8')
            if parser.sections():
                # 将每个 section 转换为字典，键为选项名，值为选项值
                self.ini_data = {section: dict(parser.items(section)) for section in parser.sections()}
            else:
                self._get_logger().warning(f"INI 文件内容为空或无效: {ini_path}")
        except FileNotFoundError:
            self._get_logger().error(f"INI 文件未找到: {ini_path}")
        except PermissionError:
            self._get_logger().error(f"读取 INI 文件权限被拒绝: {ini_path}")

    def read_yaml(self, yaml_path: str) -> None:
        """
        读取 YAML 测试数据文件

        使用 PyYAML 的 safe_load 方法解析 YAML 文件。

        参数：
            yaml_path: YAML 文件的绝对路径

        注意：
            使用 yaml.safe_load() 确保安全性，避免执行恶意代码
        """
        try:
            if os.path.exists(yaml_path):
                with open(yaml_path, 'r', encoding='utf-8') as file:
                    self.yaml_data = yaml.safe_load(file)
            else:
                self._get_logger().warning(f"YAML 文件不存在: {yaml_path}")
        except PermissionError:
            self._get_logger().error(f"读取 YAML 文件权限被拒绝: {yaml_path}")
        except Exception as e:
            self._get_logger().error(f"读取 YAML 文件时发生错误 {yaml_path}: {e}")


if __name__ == "__main__":
    # 测试代码：验证数据读取功能
    from config.config import login_success_data, login_false_data

    print("登录成功测试数据:")
    print(login_success_data)
    list1 = login_success_data[0].keys()
    print(f"数据字段: {list(list1)}")

    print(f"\n登录失败预期错误: {login_false_data[1].get('expected_error')}")
    print("\n遍历登录成功数据:")
    for x in login_success_data:
        a, b, c, d = x.values()
        print(f"  {a} | {b} | {c} | {d}")
