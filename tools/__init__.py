#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工具模块

提供项目中常用的工具类和函数。

导出的公共接口：
    - logger: 日志记录器
    - logs: 通用函数日志装饰器
    - test_logger: pytest 测试用例专用日志装饰器
    - timer: 函数执行耗时统计装饰器
    - asserter: 断言检查装饰器

使用示例：
    # 方式一：直接导入 logger
    from tools import logger
    logger.info('日志消息')

    # 方式二：导入装饰器
    from tools import logs, test_logger, timer

    @test_logger
    def test_example():
        pass
"""

from tools.logs import logger
from tools.decorators import logs, log_test, timer, asserter

__all__ = [
    'logger',
    'logs',
    'log_test',
    'timer',
    'asserter',
]
