#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目主入口文件

运行此文件可以正确设置 Python 路径，确保所有模块都能被正确导入。

使用方式：
    python main.py
    python main.py --test
    python main.py --test hr
"""

import os
import sys
import argparse


def main():
    """主入口函数"""
    parser = argparse.ArgumentParser(description='MU UI 测试框架', add_help=False)
    parser.add_argument('--help', action='store_true', help='显示帮助信息')
    parser.add_argument('module', nargs='?', default='', help='指定测试模块')
    
    args = parser.parse_args()
    
    if args.help:
        print(f"项目根目录: {PROJECT_ROOT}")
        print("\nMU UI 测试框架")
        print("使用方式:")
        print("  python main.py              # 运行所有测试")
        print("  python main.py hr           # 运行 HR 模块测试")
        print("  python main.py login        # 运行登录模块测试")
        print("  python main.py --help       # 显示帮助")
    else:
        # 默认运行测试
        run_tests(args.module)


def run_tests(module=''):
    """运行测试"""
    import pytest
    
    if module:
        test_path = f"test_case/test_{module}.py"
    else:
        test_path = "test_case/"
    
    print(f"运行测试: {test_path}")
    pytest.main(['-v', '--alluredir', 'reports/allure-report', test_path])


if __name__ == '__main__':
    main()

