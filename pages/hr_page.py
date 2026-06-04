#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HR 页面对象模块

封装 HR 页面元素的定位和操作，继承自 BasePage。
提供应聘者搜索功能的相关页面操作方法。

页面元素：
    - name_locator: 姓名输入框
    - email_locator: 邮箱输入框
    - phone_locator: 电话输入框
    - ageRange_locator: 年龄范围选择框
    - channel_locator: 渠道选择框
    - keyword_locator: 关键词搜索框
    - search_button: 搜索按钮

使用示例：
    hr_page = HRPage()
    hr_page.search_success('张三', 'zhangsan@example.com', '13800138000')
"""

import time
from time import sleep

import pytest

from common.url import LOGIN_URL
from pages.base_page import BasePage
from tools.logs import logger


class HRPage(BasePage):
    """
    HR 页面对象类

    继承 BasePage，共享浏览器驱动和基础操作方法。
    封装 HR 管理模块的页面元素定位和操作。

    类属性（页面元素定位器）：
        - url: 页面 URL 地址
        - name_locator: 姓名输入框 (id: name)
        - email_locator: 邮箱输入框 (id: email)
        - phone_locator: 电话输入框 (id: phone)
        - ageRange_locator: 年龄范围选择框 (id: ageRange)
        - channel_locator: 渠道选择框 (id: channel)
        - keyword_locator: 关键词搜索框 (id: keyword)
        - search_button: 搜索按钮 (class: ant-btn)
    """

    # 页面 URL
    url = 'https://talent.seawolferp.com/resumeMgt'

    # 页面元素定位器
    name_locator = ('id', 'name')
    email_locator = ('id', 'email')
    phone_locator = ('id', 'phone')
    ageRange_locator = ('id', 'ageRange')
    channel_locator = ('id', 'channel')
    keyword_locator = ('id', 'keyword')
    search_button = ('class', 'ant-btn')

    def search_success(self, name: str, email: str, phone: str) -> None:
        """
        执行有效的应聘者搜索（成功场景）

        在页面上输入有效的姓名、邮箱和电话，执行搜索操作。

        参数：
            name: 姓名
            email: 邮箱
            phone: 电话号码

        测试步骤：
            1. 打开 HR 搜索页面
            2. 输入姓名
            3. 等待 1 秒
            4. 输入邮箱
            5. 等待 1 秒
            6. 输入电话
            7. 等待 1 秒
            8. 点击搜索按钮
        """
        logger.info(f'开始执行有效搜索：姓名={name}, 邮箱={email}, 电话={phone}')

        # 打开 HR 搜索页面
        self.get(self.url)
        logger.info(f'打开 HR 页面：{self.url}')

        # 依次输入搜索条件
        self.input_text(self.name_locator, name)
        logger.debug(f'输入姓名：{name}')
        sleep(1)

        self.input_text(self.email_locator, email)
        logger.debug(f'输入邮箱：{email}')
        sleep(1)

        self.input_text(self.phone_locator, phone)
        logger.debug(f'输入电话：{phone}')
        sleep(1)

        # 点击搜索按钮
        self.click(self.search_button)
        logger.info('点击搜索按钮，搜索完成')

    def search_false(self, name: str, email: str, phone: str) -> None:
        """
        执行无效的应聘者搜索（失败场景）

        在页面上输入无效或不完整的搜索条件，执行搜索操作。
        与 search_success 的区别是不添加等待时间。

        参数：
            name: 姓名
            email: 邮箱
            phone: 电话号码

        测试步骤：
            1. 打开 HR 搜索页面
            2. 输入姓名
            3. 输入邮箱
            4. 输入电话
            5. 点击搜索按钮
        """
        logger.info(f'开始执行无效搜索：姓名={name}, 邮箱={email}, 电话={phone}')

        # 打开 HR 搜索页面
        self.get(self.url)
        logger.info(f'打开 HR 页面：{self.url}')

        # 依次输入搜索条件（不等待）
        self.input_text(self.name_locator, name)
        logger.debug(f'输入姓名：{name}')

        self.input_text(self.email_locator, email)
        logger.debug(f'输入邮箱：{email}')

        self.input_text(self.phone_locator, phone)
        logger.debug(f'输入电话：{phone}')

        # 点击搜索按钮
        self.click(self.search_button)
        logger.info('点击搜索按钮，搜索完成')


if __name__ == '__main__':
    """
    调试入口：直接运行 hr_page.py 执行单个搜索测试
    """
    hr_page = HRPage()
    try:
        # 执行有效搜索测试
        hr_page.search_success('倪世通', 'nst1108@icloud.com', '17553021677')
        hr_page.screenshot()
        logger.info('HR 页面调试执行完成')
    finally:
        # 确保浏览器关闭
        hr_page.quit()
