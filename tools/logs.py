#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日志模块

提供统一的日志记录功能，支持同时输出到控制台和文件。
使用延迟初始化模式，避免模块导入时的循环依赖问题。

主要功能：
    - 控制台和文件双输出
    - 可配置的日志级别
    - 自定义日志格式
    - 延迟初始化避免循环依赖
    - 控制台日志分级颜色显示

使用示例：
    # 方式一：直接使用全局 logger 实例
    from tools.logs import logger
    logger.info('这是一条信息日志')

    # 方式二：通过 get_logger 函数获取新的日志记录器
    from tools.logs import get_logger
    custom_logger = get_logger('custom_name')
    custom_logger.warning('这是一条警告日志')

    # 方式三：指定自定义日志文件路径
    custom_logger = get_logger('custom', filename='/path/to/custom.log')
"""

import logging
import os
import sys
from typing import Optional, Dict, Any


class ColoredFormatter(logging.Formatter):
    """
    彩色日志格式化器

    为控制台输出添加 ANSI 颜色代码，使不同日志级别显示不同颜色。
    继承自 logging.Formatter，通过重写 format() 方法实现颜色添加。

    颜色方案：
        - DEBUG:    白色 (\\033[37m) - 表示详细的调试信息
        - INFO:     绿色 (\\033[32m) - 表示一般信息
        - WARNING:  黄色 (\\033[33m) - 表示警告信息
        - ERROR:    红色 (\\033[31m) - 表示错误信息
        - CRITICAL: 紫色 (\\033[35m) - 表示严重错误

    注意：
        - 颜色只会在支持 ANSI 颜色的终端中显示（如 Linux/macOS 终端、Windows Terminal）
        - Windows CMD 默认不支持 ANSI 颜色，可使用 Windows Terminal 或 PyCharm 终端
        - 文件日志不会有颜色，保持原始格式
    """

    # ANSI 转义码：用于终端颜色控制
    RESET = '\033[0m'   # 重置颜色和样式
    COLORS = {
        # 白色 - 用于调试信息，最详细
        'DEBUG': '\033[37m',
        # 绿色 - 用于一般提示信息
        'INFO': '\033[32m',
        # 黄色 - 用于警告信息，需要注意但不是错误
        'WARNING': '\033[33m',
        # 红色 - 用于错误信息
        'ERROR': '\033[31m',
        # 紫色 - 用于严重错误，可能导致程序崩溃
        'CRITICAL': '\033[35m',
    }

    def format(self, record: logging.LogRecord) -> str:
        """
        格式化日志记录，为日志级别添加颜色

        参数：
            record: 日志记录对象，包含级别、消息、时间等信息

        返回：
            格式化后的日志字符串，级别名称带有颜色

        实现逻辑：
            1. 调用父类方法进行基础格式化
            2. 根据日志级别查找对应颜色代码
            3. 将日志字符串中的级别名称替换为带颜色的版本
        """
        # 调用父类的 format 方法，获取基础格式化结果
        log_obj = logging.Formatter.format(self, record)

        # 获取当前日志的级别名称（如 DEBUG、INFO、WARNING 等）
        levelname = record.levelname

        # 如果该级别有对应的颜色配置，则添加颜色
        if levelname in self.COLORS:
            color_code = self.COLORS[levelname]
            # 替换日志字符串中的级别名称为带颜色的版本
            # 例如：'ERROR' -> '\033[31mERROR\033[0m'
            log_obj = log_obj.replace(
                f'{levelname}',
                f'{color_code}{levelname}{self.RESET}'
            )

        return log_obj


class LazyLogger:
    """
    延迟日志记录器类

    使用单例模式 + 延迟初始化策略，确保日志系统只在首次使用时才初始化。
    这样做的好处是：
        1. 避免模块导入时的循环依赖问题
        2. 减少程序启动时的加载时间
        3. 配置可以动态修改（初始化后才生效）

    使用方式：
        logger = LazyLogger.get_logger()

    内部机制：
        - 首次调用 get_logger() 时触发 _ensure_init()
        - _ensure_init() 创建日志记录器并缓存到 _instance
        - 后续调用直接返回缓存的实例，不再重新初始化
    """

    # 日志记录器单例实例，首次初始化后缓存
    _instance: Optional[logging.Logger] = None
    # 初始化状态标志，避免重复初始化
    _initialized: bool = False

    @classmethod
    def _ensure_init(cls) -> None:
        """
        确保日志系统已初始化

        这是延迟初始化的核心方法。
        只有当 _initialized 为 False 时才会执行初始化。
        初始化完成后设置 _initialized = True，下次调用直接跳过。
        """
        if not cls._initialized:
            # 确保能正确导入 common.paths
            sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

            # 从 common.paths 获取日志目录路径
            from common.paths import LOG_DIR

            # 构建日志配置字典
            log_config = {
                'name': 'logs',                                    # 日志记录器名称
                'filename': os.path.join(LOG_DIR, 'logs.log'),    # 日志文件路径
                'mode': 'a',                                       # 文件追加模式
                'encoding': 'utf-8',                               # 文件编码
                'fmt': None,                                       # 使用默认格式
                'debug': True                                      # 调试模式
            }

            # 调用 _create_logger 创建并配置日志记录器
            cls._instance = _create_logger(**log_config)

            # 标记已初始化
            cls._initialized = True

    @classmethod
    def get_logger(cls) -> logging.Logger:
        """
        获取日志记录器实例（对外入口）

        这是 LazyLogger 类的主要对外接口。
        首次调用时会触发初始化，后续调用直接返回已缓存的实例。

        返回：
            logging.Logger 实例，可直接用于记录日志
        """
        cls._ensure_init()
        return cls._instance


def _create_logger(name: str, filename: str, mode: str = 'a', encoding: str = 'utf-8',
                   fmt: Optional[str] = None, debug: bool = False) -> logging.Logger:
    """
    创建并配置日志记录器（核心函数）

    此函数是日志系统的核心，负责：
        1. 创建日志记录器（Logger）
        2. 配置日志级别
        3. 设置处理器（Handler）- 同时输出到控制台和文件
        4. 设置格式化器（Formatter）- 控制台使用彩色格式化器

    参数：
        name:        日志记录器名称，用于标识不同的日志来源
        filename:    日志文件的完整路径
        mode:        文件打开模式，'a' 表示追加模式，'w' 表示覆盖模式
        encoding:    文件编码，推荐使用 'utf-8'
        fmt:         日志格式字符串，None 表示使用默认格式
        debug:       调试模式开关
                     - True:  文件和控制台都输出 DEBUG 及以上级别
                     - False: 文件输出 WARNING 及以上，控制台输出 INFO 及以上

    返回：
        配置完成的 logging.Logger 实例

    默认日志格式：
        '%(asctime)s %(levelname)s [%(name)s] [%(filename)s (%(funcName)s:%(lineno)d)]: %(message)s'

    示例输出：
        '2024-08-19 14:30:25 INFO [logs] [test.py (main:10)]: 这是一条日志'
    """
    # 设置根日志级别为 ERROR，防止第三方库（如 requests）的日志干扰
    logging.basicConfig(level=logging.ERROR)

    # 获取或创建日志记录器
    logger = logging.getLogger(name)

    # 重要：如果 logger 已有 handler，先清除避免重复输出
    # 这是因为同名 logger 被多次调用 get_logger 时会累加 handler
    if logger.handlers:
        logger.handlers.clear()

    # 设置日志记录器本身的级别为 DEBUG，允许所有级别的消息通过
    # 实际的过滤由 Handler 的级别决定
    logger.setLevel(logging.DEBUG)

    # 禁用日志传播到 root logger，避免重复输出
    # 当 propagate=True 时，日志会同时发送给当前 logger 的 handlers 和 parent logger 的 handlers
    # 设置为 False 后，日志只通过当前 logger 的 handlers 输出
    logger.propagate = False

    # 根据 debug 参数设置文件和控制台的日志级别
    if debug:
        # 调试模式：详细记录所有信息
        file_level = logging.DEBUG      # 文件记录 DEBUG 及以上
        console_level = logging.DEBUG  # 控制台显示 DEBUG 及以上
    else:
        # 生产模式：文件记录重要信息，控制台显示一般信息
        file_level = logging.WARNING    # 文件记录 WARNING 及以上
        console_level = logging.INFO    # 控制台显示 INFO 及以上

    # 设置日志格式
    if fmt is None:
        # 默认格式：时间 级别 [记录器名] [文件名 (函数名:行号)]: 消息
        fmt = '%(asctime)s %(levelname)s [%(name)s] [%(filename)s (%(funcName)s:%(lineno)d)]: %(message)s'

    # ========== 文件处理器配置 ==========
    # 创建文件处理器，负责将日志写入文件
    file_handler = logging.FileHandler(filename=filename, mode=mode, encoding=encoding)
    file_handler.setLevel(file_level)  # 设置文件的日志级别
    file_formatter = logging.Formatter(fmt=fmt)  # 文件使用普通格式化器（无颜色）
    file_handler.setFormatter(file_formatter)

    # ========== 控制台处理器配置 ==========
    # 创建控制台处理器，负责将日志输出到终端
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)  # 设置控制台的日志级别
    console_formatter = ColoredFormatter(fmt=fmt)  # 控制台使用彩色格式化器
    console_handler.setFormatter(console_formatter)

    # 将处理器添加到日志记录器
    # 一个 Logger 可以添加多个 Handler，实现同时输出到多个目标
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


def get_logger(name: str, filename: Optional[str] = None, mode: str = 'a',
               encoding: str = 'utf-8', fmt: Optional[str] = None,
               debug: bool = False) -> logging.Logger:
    """
    获取日志记录器的便捷函数

    提供一个简单的接口来获取日志记录器。
    如果未指定 filename，会自动使用 common.paths.LOG_DIR 构建日志路径。

    参数：
        name:        日志记录器名称
        filename:    日志文件路径，默认为 None（自动使用 LOG_DIR/logs.log）
        mode:        文件打开模式，'a' 追加，'w' 覆盖
        encoding:    文件编码
        fmt:         日志格式字符串
        debug:       调试模式开关

    返回：
        logging.Logger 实例

    使用示例：
        # 使用默认日志文件
        logger = get_logger('my_module')

        # 使用自定义日志文件
        logger = get_logger('my_module', filename='/path/to/app.log')

        # 禁用调试模式
        logger = get_logger('my_module', debug=False)
    """
    # 如果未指定日志文件路径，使用默认的 LOG_DIR
    if filename is None:
        # 确保能正确导入 common.paths
        sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
        from common.paths import LOG_DIR
        filename = os.path.join(LOG_DIR, 'logs.log')

    # 调用核心函数创建日志记录器
    return _create_logger(name, filename, mode, encoding, fmt, debug)


# 模块级全局 logger 实例
# 其他模块可以直接 `from tools.logs import logger` 使用
# 首次导入时会触发 LazyLogger 的延迟初始化
logger = LazyLogger.get_logger()


if __name__ == '__main__':
    """
    模块自测代码

    运行 `python tools/logs.py` 可测试日志功能。
    验证各日志级别的显示效果和颜色。
    """
    test_logger = get_logger('logs')

    print("=" * 60)
    print("日志颜色测试 - 各级别日志显示效果")
    print("=" * 60)
    print()

    test_logger.debug('这是 DEBUG 级别日志 - 白色 - 用于调试信息')
    test_logger.info('这是 INFO 级别日志 - 绿色 - 用于一般信息')
    test_logger.warning('这是 WARNING 级别日志 - 黄色 - 用于警告信息')
    test_logger.error('这是 ERROR 级别日志 - 红色 - 用于错误信息')

    print()
    print("=" * 60)
    print("测试完成")
    print("=" * 60)
