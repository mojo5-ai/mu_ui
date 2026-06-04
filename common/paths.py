#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
路径配置文件

定义项目中所有使用的路径常量。

路径计算方式：
    通过 __file__ (当前文件路径) 向上追溯来获取项目根目录
    common/paths.py -> common/ -> mu_ui/ (项目根目录)

浏览器路径说明：
    - 默认使用相对路径（基于项目父目录 browsers/）
    - 可通过 config/config.ini 中的 [CHROME_CONFIG] 配置覆盖
    - chrome_binary 和 chrome_driver 配置优先于默认值

使用示例：
    from common.paths import ROOT_DIR, LOG_DIR, CHROMEBROWSER_DIR
    print(f'项目根目录: {ROOT_DIR}')
    print(f'日志目录: {LOG_DIR}')
    print(f'Chrome浏览器: {CHROMEBROWSER_DIR}')
"""

import os

# 获取当前文件的绝对路径
_CURRENT_FILE = os.path.abspath(__file__)
# 获取 common 目录的路径
_COMMON_DIR = os.path.dirname(_CURRENT_FILE)
# 获取项目根目录 (mu_ui)
ROOT_DIR = os.path.dirname(_COMMON_DIR)
# 获取项目根目录的父目录
PARENT_DIR = os.path.dirname(ROOT_DIR)

# ==================== 配置和输出路径（优先定义，供后续使用）====================
# INI 配置文件路径
CONFIG_DIR = os.path.join(ROOT_DIR, r"config\config.ini")
# 验证码图片保存路径
CAPTCHA_DIR = os.path.join(ROOT_DIR, r"output\captcha_images")
# 截图图片保存路径
SCREENSHOT_DIR = os.path.join(ROOT_DIR, r"output\screenshot_images")
# 日志文件保存路径
LOG_DIR = os.path.join(ROOT_DIR, r"output\logs")
# 测试报告保存路径
REPORT_DIR = os.path.join(ROOT_DIR, r"output\reports")

# ==================== 测试数据路径 ====================
# 登录测试数据 YAML 文件路径
LOGIN_DATA = os.path.join(ROOT_DIR, r"test_data\login_data.yaml")
# HR 模块测试数据 YAML 文件路径
HR_DATA = os.path.join(ROOT_DIR, r"test_data\hr_data.yaml")


def _get_browser_path(config_section: str, config_key: str, default_subpath: str) -> str:
    """
    获取浏览器路径，支持配置覆盖

    优先使用 config/config.ini 中的配置值，
    如果配置为空，则使用基于 PARENT_DIR 的默认路径。

    参数：
        config_section: 配置区块名称（如 'CHROME_CONFIG'）
        config_key:    配置项名称（如 'chrome_binary'、'chrome_driver'）
        default_subpath: 默认相对路径（如 r'browsers/google_windows/chrome-win64/chrome.exe'）

    返回：
        浏览器可执行文件或驱动程序的完整路径

    配置示例（config.ini）：
        [CHROME_CONFIG]
        chrome_binary = D:\\Chrome\\chrome.exe
        chrome_driver = D:\\Chrome\\chromedriver.exe
    """
    # 直接读取 INI 配置文件，避免循环依赖
    import configparser
    config = configparser.ConfigParser()
    config.read(CONFIG_DIR, encoding='utf-8')

    # 尝试从配置获取
    try:
        config_value = config.get(config_section, config_key)
    except (configparser.NoSectionError, configparser.NoOptionError):
        config_value = None

    # 如果配置有值且路径存在，直接使用配置值
    if config_value and os.path.exists(config_value):
        return config_value

    # 否则使用默认路径
    default_path = os.path.join(PARENT_DIR, default_subpath)
    if os.path.exists(default_path):
        return default_path

    # 路径都不存在时返回配置的默认值（可能为空字符串）
    return config_value or default_path


# ==================== 浏览器相关路径 ====================

# Chrome 浏览器路径
# 优先使用配置值，其次使用默认路径
# 配置键: chrome_binary
# 默认路径: browsers/google_windows/chrome-win64/chrome.exe
CHROMEBROWSER_DIR = _get_browser_path(
    'CHROME_CONFIG',
    'chrome_binary',
    r'browsers\google_windows\chrome-win64\chrome.exe'
)

# ChromeDriver 驱动路径
# 优先使用配置值，其次使用默认路径
# 配置键: chrome_driver
# 默认路径: browsers/google_windows/chromedriver-win64/chromedriver.exe
CHROMEDRIVER_DIR = _get_browser_path(
    'CHROME_CONFIG',
    'chrome_driver',
    r'browsers\google_windows\chromedriver-win64\chromedriver.exe'
)


if __name__ == '__main__':
    """
    调试用：打印所有路径信息
    """
    print(f"=" * 60)
    print(f"项目根目录 (ROOT_DIR): {ROOT_DIR}")
    print(f"=" * 60)
    print()
    print(f"浏览器路径:")
    print(f"  CHROMEBROWSER_DIR: {CHROMEBROWSER_DIR}")
    print(f"  CHROMEDRIVER_DIR: {CHROMEDRIVER_DIR}")
    print()
    print(f"配置文件路径:")
    print(f"  CONFIG_DIR: {CONFIG_DIR}")
    print()
    print(f"输出目录:")
    print(f"  LOG_DIR: {LOG_DIR}")
    print(f"  CAPTCHA_DIR: {CAPTCHA_DIR}")
    print(f"  SCREENSHOT_DIR: {SCREENSHOT_DIR}")
    print(f"  REPORT_DIR: {REPORT_DIR}")
    print()
    print(f"测试数据路径:")
    print(f"  LOGIN_DATA: {LOGIN_DATA}")
    print(f"  HR_DATA: {HR_DATA}")
    print()
    print(f"路径是否存在检查:")
    print(f"  CHROMEBROWSER_DIR exists: {os.path.exists(CHROMEBROWSER_DIR)}")
    print(f"  CHROMEDRIVER_DIR exists: {os.path.exists(CHROMEDRIVER_DIR)}")
