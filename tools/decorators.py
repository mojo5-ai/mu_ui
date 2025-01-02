#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# author: jamin
# date: 2024/9/18
# description: UI Python script.
import functools
# import logging
import os
import time

from tools.logs import logger

# 添加日志格式,并输出日志文件到logs.txt
# 设置日志等级背景色
# logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s ( %(levelname)s ): %(message)s',
#                     filename='../output/logs/logs.txt',encoding='utf-8')

# def setup_logger(logger_name, log_file):
#     # 确保日志文件的目录存在
#     log_dir = os.path.dirname(log_file)
#     if not os.path.exists(log_dir):
#         os.makedirs(log_dir)
#
#     # 创建 logger
#     logger = logging.getLogger(logger_name)
#     logger.setLevel(logging.INFO)
#
#     # 创建 handler
#     handler = logging.FileHandler(log_file)
#     handler.setLevel(logging.INFO)
#
#     # 设置 formatter
#     formatter = logging.Formatter('%(asctime)s - %(name)s ( %(levelname)s ): %(message)s')
#     handler.setFormatter(formatter)
#
#     # 添加 handler 到 logger
#     logger.addHandler(handler)
#
#     return logger


def logs(func):
    """装饰器"""

    @functools.wraps(func)  # inner.__name__ = func.__name__ ; inner___doc__ = func.__doc__
    def inner(*args, **kwargs):
        logger.info(f"执行函数 {func.__name__}")
        res = func(*args, **kwargs)
        logger.info(f"函数 {func.__name__} 执行结果为 {res}")
        return res

    return inner


def calculater(func):
    @functools.wraps(func)  # inner.__name__ = func.__name__ ; inner___doc__ = func.__doc__
    def inner(*args, **kwargs):

        res = func(*args, **kwargs)
        return res

    return inner


def timer(func):
    @functools.wraps(func)  # inner.__name__ = func.__name__ ; inner___doc__ = func.__doc__
    def inner(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        end = time.time()
        elapsed_time = end - start
        logger.info(f"函数 {func.__name__} 用时 {elapsed_time:.4f} s")
        return res

    return inner


def asserter(func):
    """
    装饰器：在函数执行前后进行断言检查
    """
    def wrapper(*args, **kwargs):
        # 在函数执行前进行断言检查
        try:
            _assert_before(func, *args, **kwargs)
        except AssertionError as e:
            logger.error(f"Assertion error before function {func.__name__}: {e}")
            raise

        # 执行函数
        result = func(*args, **kwargs)

        # 在函数执行后进行断言检查
        try:
            _assert_after(func, result, *args, **kwargs)
        except AssertionError as e:
            logger.error(f"Assertion error after function {func.__name__}: {e}")
            raise

        return result
    return wrapper


def _assert_before(func, *args, **kwargs):
    """
    在函数执行前进行断言检查
    """
    # 示例断言：检查输入参数是否符合要求
    assert len(args) > 0, f"Function {func.__name__} requires at least one positional argument"
    assert 'key' in kwargs, f"Function {func.__name__} requires a keyword argument 'key'"


def _assert_after(func, result, *args, **kwargs):
    """
    在函数执行后进行断言检查
    """
    # 示例断言：检查输出结果是否符合要求
    assert isinstance(result, int), f"Function {func.__name__} should return an integer"


if __name__ == '__main__':
    # # 使用 setup_logger 函数初始化日志
    # logger = setup_logger(__name__, '../output/logs/logs.txt')
    # logger.info("hello world")

    # @timer
    # @calculater
    # @asserter
    @logs
    def add(a, b):
        return a + b
    print(add(1, 2))

