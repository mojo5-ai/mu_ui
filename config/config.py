"""
配置管理模块

提供统一的配置管理功能，支持 INI 和 YAML 格式的配置文件。
使用延迟初始化模式，避免模块导入时的循环依赖问题。

配置加载策略：
    - 配置文件在首次访问时才加载
    - 加载后的配置会缓存到内存中
    - 后续访问直接返回缓存数据，提高访问速度

主要功能：
    - INI 配置文件读取（Chrome、MySQL、URL、企业微信配置）
    - YAML 测试数据读取（登录测试数据、HR 查询测试数据）
    - 统一的配置访问接口
"""

import os
from typing import Dict, Any, List


class LazyConfig:
    """
    延迟配置管理类

    使用单例模式和延迟加载策略，确保配置只在首次访问时才加载，
    避免模块导入时的性能问题和潜在循环依赖。

    类属性：
        _config_cache: 配置数据缓存字典
        _initialized: 是否已加载配置标志
    """

    # 配置缓存字典，存储所有已加载的配置
    _config_cache: Dict[str, Any] = {}
    # 初始化标志，确保配置只加载一次
    _initialized: bool = False

    @classmethod
    def _ensure_init(cls) -> None:
        """
        确保配置已初始化，若未初始化则从配置文件加载

        此方法会在首次调用 get() 时自动触发，负责：
            1. 读取 INI 配置文件（Chrome、MySQL、URL、企业微信）
            2. 读取 YAML 测试数据文件（登录、HR 查询）
            3. 将所有配置缓存到 _config_cache
        """
        if not cls._initialized:
            # 延迟导入，避免循环依赖
            from tools.read_data import ReaderData
            from common.paths import CONFIG_DIR, LOGIN_DATA, HR_DATA, LOG_DIR

            # 读取 INI 配置文件
            config_data = ReaderData(ini_path=CONFIG_DIR).ini_data
            cls._config_cache['CHROME_CONFIG'] = config_data.get('CHROME_CONFIG')
            cls._config_cache['MYSQL_CONFIG'] = config_data.get('MYSQL_CONFIG')
            cls._config_cache['URL_CONFIG'] = config_data.get('URL_CONFIG')
            cls._config_cache['WECOM_CONFIG'] = config_data.get('WECOM_CONFIG')

            # 读取登录测试数据 YAML
            login_data = ReaderData(yaml_path=LOGIN_DATA).yaml_data
            cls._config_cache['login_success_data'] = login_data.get('login_success_data')
            cls._config_cache['login_false_data'] = login_data.get('login_false_data')

            # 读取 HR 查询测试数据 YAML
            hr_search_data = ReaderData(yaml_path=HR_DATA).yaml_data
            cls._config_cache['hr_search_success_data'] = hr_search_data.get('hr_search_success_data')
            cls._config_cache['hr_search_false_data'] = hr_search_data.get('hr_search_false_data')

            # 存储日志目录路径
            cls._config_cache['LOG_DIR'] = LOG_DIR

            # 标记已初始化
            cls._initialized = True

    @classmethod
    def get(cls, key: str, default: Any = None) -> Any:
        """
        获取配置值

        参数：
            key: 配置项的键名
            default: 当配置项不存在时返回的默认值

        返回：
            配置项的值，若不存在则返回 default
        """
        cls._ensure_init()
        return cls._config_cache.get(key, default)


def get_config(key: str, default: Any = None) -> Any:
    """
    获取配置的统一入口函数

    参数：
        key: 配置项的键名
        default: 当配置项不存在时返回的默认值

    返回：
        配置项的值
    """
    return LazyConfig.get(key, default)


def get_chrome_config() -> Dict[str, str]:
    """
    获取 Chrome 浏览器配置

    返回：
        Chrome 配置字典，包含无头模式、沙盒等选项
    """
    return LazyConfig.get('CHROME_CONFIG', {})


def get_mysql_config() -> Dict[str, str]:
    """
    获取 MySQL 数据库配置

    返回：
        MySQL 配置字典，包含主机、端口、用户名、密码等
    """
    return LazyConfig.get('MYSQL_CONFIG', {})


def get_url_config() -> Dict[str, str]:
    """
    获取 URL 配置

    返回：
        URL 配置字典，包含各种环境的服务地址
    """
    return LazyConfig.get('URL_CONFIG', {})


def get_wecom_config() -> Dict[str, str]:
    """
    获取企业微信配置

    返回：
        企业微信配置字典
    """
    return LazyConfig.get('WECOM_CONFIG', {})


def get_login_success_data() -> List[Dict[str, str]]:
    """
    获取登录成功测试数据

    返回：
        登录成功测试数据列表，每项包含用户名、密码、预期结果等
    """
    return LazyConfig.get('login_success_data', [])


def get_login_false_data() -> List[Dict[str, str]]:
    """
    获取登录失败测试数据

    返回：
        登录失败测试数据列表，每项包含用户名、密码、预期结果等
    """
    return LazyConfig.get('login_false_data', [])


def get_hr_search_success_data() -> List[Dict[str, str]]:
    """
    获取 HR 查询成功测试数据

    返回：
        HR 查询成功测试数据列表
    """
    return LazyConfig.get('hr_search_success_data', [])


def get_hr_search_false_data() -> List[Dict[str, str]]:
    """
    获取 HR 查询失败测试数据

    返回：
        HR 查询失败测试数据列表
    """
    return LazyConfig.get('hr_search_false_data', [])


def get_log_config() -> Dict[str, Any]:
    """
    获取日志配置

    返回：
        日志配置字典，包含日志名称、文件路径、编码、格式等
    """
    from common.paths import LOG_DIR
    return {
        'name': 'logs',
        'filename': os.path.join(LOG_DIR, 'logs.log'),
        'mode': 'a',
        'encoding': 'utf-8',
        'fmt': None,
        'debug': True
    }


# ==================== 模块级配置实例 ====================
# 这些配置在首次导入时会自动加载到缓存

# Chrome 浏览器配置
CHROME_CONFIG = get_chrome_config()
# MySQL 数据库配置
MYSQL_CONFIG = get_mysql_config()
# URL 配置
URL_CONFIG = get_url_config()
# 企业微信配置
WECOM_CONFIG = get_wecom_config()

# 登录测试数据
login_success_data = get_login_success_data()
login_false_data = get_login_false_data()

# HR 查询测试数据
hr_search_success_data = get_hr_search_success_data()
hr_search_false_data = get_hr_search_false_data()

# 日志配置
LOG_CONFIG = get_log_config()
