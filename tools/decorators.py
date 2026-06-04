#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
装饰器模块

提供常用的函数装饰器，包括日志记录、计时、断言等。
用于简化重复性的代码逻辑，提高代码可读性。

主要装饰器：
    - logs: 通用函数日志装饰器
    - test_logger: pytest 测试用例专用日志装饰器
    - timer: 函数执行耗时统计
    - asserter: 断言前后检查

使用示例：
    # 通用函数日志
    @logs
    def my_function():
        pass

    # 测试用例日志（自动记录测试数据）
    @test_logger
    def test_example(self, data):
        pass
"""

import functools
import time
from typing import Any, Callable

from tools.logs import logger


def logs(func: Callable) -> Callable:
    """
    通用函数日志装饰器

    在函数执行前后自动记录日志，包括：
        - 函数开始执行
        - 函数执行结果（返回值）

    适用于普通函数的日志记录。

    参数：
        func: 被装饰的函数

    示例：
        @logs
        def add(a, b):
            return a + b

        result = add(1, 2)
        # 输出：
        # INFO - 执行函数 add
        # INFO - 函数 add 执行结果为 3
    """
    @functools.wraps(func)
    def inner(*args, **kwargs):
        logger.info(f"执行函数 {func.__name__}")
        try:
            result = func(*args, **kwargs)
            logger.info(f"函数 {func.__name__} 执行结果为 {result}")
            return result
        except Exception as e:
            logger.error(f"函数 {func.__name__} 执行异常: {e}")
            raise
    return inner


def log_test(func: Callable) -> Callable:
    """
    pytest 测试用例专用日志装饰器

    针对测试场景优化，自动记录：
        - 测试用例开始执行
        - 测试数据摘要
        - 测试执行结果（成功/失败）
        - 测试耗时

    装饰的测试方法会自动获取 self.data 参数并记录测试数据内容。

    参数：
        func: 被装饰的测试方法（通常为 test_xxx 方法）

    示例：
        class TestHR:
            @log_test
            def test_hr_search_success(self, data):
                # 自动记录：测试开始、测试数据、测试结果
                pass

    注意：
        - 依赖 pytest 框架
        - 测试方法应包含 data 参数（来自 @pytest.mark.parametrize）
        - 使用 @functools.wraps 保留原函数元数据
    """
    @functools.wraps(func)
    def inner(*args, **kwargs):
        # 获取测试数据（如果有）
        test_data = None
        # 尝试从 kwargs 获取 data 参数
        if 'data' in kwargs:
            test_data = kwargs['data']
        # 尝试从 args 获取（self 后的第一个参数通常是 data）
        elif len(args) > 1:
            test_data = args[1]

        # 记录测试开始
        logger.info(f"[{'='*50}]")
        logger.info(f"测试开始: {func.__name__}")

        # 如果有测试数据，记录数据摘要
        if test_data:
            data_title = test_data.get('title', '未命名') if isinstance(test_data, dict) else str(test_data)
            logger.info(f"测试数据: {data_title}")
            # 脱敏处理：隐藏密码等敏感信息
            safe_data = _mask_sensitive_data(test_data)
            logger.debug(f"完整测试数据: {safe_data}")

        # 记录开始时间
        start_time = time.time()

        # 执行测试函数
        try:
            result = func(*args, **kwargs)
            # 计算耗时
            elapsed = time.time() - start_time
            # 记录成功
            logger.info(f"测试通过: {func.__name__} (耗时: {elapsed:.2f}s)")
            logger.info(f"[{'='*50}]")
            return result
        except AssertionError as e:
            # 断言失败
            elapsed = time.time() - start_time
            logger.error(f"测试失败: {func.__name__} (耗时: {elapsed:.2f}s)")
            logger.error(f"失败原因: {e}")
            logger.info(f"[{'='*50}]")
            raise
        except Exception as e:
            # 其他异常
            elapsed = time.time() - start_time
            logger.error(f"测试异常: {func.__name__} (耗时: {elapsed:.2f}s)")
            logger.error(f"异常信息: {e}")
            logger.info(f"[{'='*50}]")
            raise

    return inner


def _mask_sensitive_data(data: dict) -> dict:
    """
    脱敏处理测试数据中的敏感信息

    敏感字段包括：password、pwd、secret、token、api_key 等

    参数：
        data: 原始测试数据字典

    返回：
        脱敏后的数据字典
    """
    if not isinstance(data, dict):
        return data

    import copy
    masked = copy.deepcopy(data)

    sensitive_keys = ['password', 'pwd', 'secret', 'token', 'api_key', 'apikey', 'secret_key']
    for key in masked:
        if any(s in key.lower() for s in sensitive_keys):
            masked[key] = '***脱敏***'

    return masked


def calculater(func: Callable) -> Callable:
    """
    计算器装饰器（保留原有功能）

    简单的函数封装，不做额外处理。

    参数：
        func: 被装饰的函数
    """
    @functools.wraps(func)
    def inner(*args, **kwargs):
        result = func(*args, **kwargs)
        return result
    return inner


def timer(func: Callable) -> Callable:
    """
    函数执行耗时统计装饰器

    记录函数的执行时间，适用于性能分析。

    参数：
        func: 被装饰的函数

    示例：
        @timer
        def slow_function():
            time.sleep(2)

        # 输出：INFO - 函数 slow_function 用时 2.0004 s
    """
    @functools.wraps(func)
    def inner(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        logger.info(f"函数 {func.__name__} 用时 {elapsed:.4f}s")
        return result
    return inner


def asserter(func: Callable) -> Callable:
    """
    断言检查装饰器

    在函数执行前后自动执行断言检查。

    使用方式：
        需要配合 _assert_before 和 _assert_after 函数使用，
        定义断言逻辑。

    参数：
        func: 被装饰的函数
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # 执行前断言检查
        try:
            _assert_before(func, *args, **kwargs)
        except AssertionError as e:
            logger.error(f"执行前断言失败: {func.__name__}: {e}")
            raise

        # 执行函数
        result = func(*args, **kwargs)

        # 执行后断言检查
        try:
            _assert_after(func, result, *args, **kwargs)
        except AssertionError as e:
            logger.error(f"执行后断言失败: {func.__name__}: {e}")
            raise

        return result

    return wrapper


def _assert_before(func: Callable, *args, **kwargs) -> None:
    """
    函数执行前的断言检查

    可在子类中重写此方法，定义执行前的断言逻辑。

    参数：
        func: 被执行的函数
        args: 函数位置参数
        kwargs: 函数关键字参数
    """
    pass


def _assert_after(func: Callable, result: Any, *args, **kwargs) -> None:
    """
    函数执行后的断言检查

    可在子类中重写此方法，定义执行后的断言逻辑。

    参数：
        func: 被执行的函数
        result: 函数返回值
        args: 函数位置参数
        kwargs: 函数关键字参数
    """
    pass
