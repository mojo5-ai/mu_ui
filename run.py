#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试执行入口模块

负责收集测试用例、执行测试、生成报告并发送通知。

功能流程：
    1. 收集测试用例（从 test_case 目录）
    2. 执行 pytest 测试
    3. 生成 Allure 测试报告
    4. 启动 Allure 服务展示报告
    5. （可选）发送企业微信通知

使用方式：
    python run.py
"""

import os
import sys

import pytest
from common.paths import REPORT_DIR, ROOT_DIR


# Allure 命令行工具路径（项目内置版本）
ALLURE_CMD = os.path.join(ROOT_DIR, 'allure-2.32.0', 'bin', 'allure.bat')


def run_case():
    """
    执行测试用例并生成报告的主流程

    执行步骤：
        1. 运行 pytest 收集并执行测试用例，结果保存到 reports/allure-report
        2. 生成 Allure HTML 报告到 reports/html
        3. 启动 Allure 服务用于查看报告

    注意：
        - reports/allure-report 是 pytest 的 --alluredir 参数指定的目录
        - reports/html 是 allure generate 生成的静态 HTML 报告目录
        - allure serve 会启动一个临时 HTTP 服务器展示报告
    """
    # 确保 reports 目录存在
    os.makedirs(REPORT_DIR, exist_ok=True)

    # Step 1: 运行 pytest 并生成 allure 原始报告
    # --alluredir: 指定 allure 原始报告的输出目录（JSON 格式）
    pytest.main([
        '-s', '-v',
        '--alluredir', os.path.join(REPORT_DIR, 'allure-report')
    ])

    # Step 2: 生成 Allure HTML 报告
    # allure generate: 将原始 JSON 报告转换为静态 HTML
    # -o: 指定 HTML 报告输出目录
    # --clean: 生成前清空输出目录
    allure_report_dir = os.path.join(REPORT_DIR, 'allure-report')
    allure_html_dir = os.path.join(REPORT_DIR, 'html')
    os.system(f'"{ALLURE_CMD}" generate "{allure_report_dir}" -o "{allure_html_dir}" --clean')

    # Step 3: 启动 Allure 服务查看报告
    # allure serve: 启动临时 HTTP 服务器展示报告
    # 浏览器访问 http://localhost:52260 查看报告
    os.system(f'"{ALLURE_CMD}" open "{allure_html_dir}"')

    # ========== 以下为企业微信通知功能（暂未启用）==========
    # 如需启用，请确保：
    # 1. config/config.ini 中配置了企业微信的 corpid、corpsecret、agentid
    # 2. WeComSender 类已正确实现
    #
    # wecom_sender = WeComSender(
    #     WECOM_CONFIG.get('corpid'),
    #     WECOM_CONFIG.get('corpsecret'),
    #     WECOM_CONFIG.get('agentid')
    # )
    # media_id = wecom_sender.upload_media(
    #     "file",
    #     os.path.join(REPORT_DIR, "html")
    # )
    # response = wecom_sender.send_message_with_attachment(media_id=media_id)
    # print(response)
