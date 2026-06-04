#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
登录页面对象模块

封装登录页面的元素定位和操作方法。
继承自 BasePage，共享浏览器驱动和基础操作方法。

页面元素：
    - 用户名输入框 (id: loginId)
    - 密码输入框 (id: password)
    - 登录按钮 (class: ant-btn-lg)

使用示例：
    login_page = LoginPage()
    login_page.login('admin', 'password123')
"""

import time

from common.url import LOGIN_URL
from pages.base_page import BasePage
from tools.logs import logger


class LoginPage(BasePage):
    """
    登录页面对象类

    继承 BasePage，共享浏览器驱动和基础操作方法。
    封装登录页面的页面元素定位和操作。

    类属性（页面元素定位器）：
        - username_locator: 用户名输入框 (id: loginId)
        - password_locator: 密码输入框 (id: password)
        - login_button_locator: 登录按钮 (class: ant-btn-lg)
    """

    # 页面元素定位器
    username_locator = ('id', 'loginId')
    password_locator = ('id', 'password')
    login_button_locator = ('class', 'ant-btn-lg')

    def login(self, username: str, password: str) -> None:
        """
        执行登录操作

        在页面上输入用户名和密码，点击登录按钮完成登录。

        参数：
            username: 用户名
            password: 密码

        测试步骤：
            1. 打开登录页面
            2. 输入用户名
            3. 输入密码
            4. 点击登录按钮
        """
        logger.info(f'开始执行登录：用户名={username}')

        # 打开登录页面
        self.get(LOGIN_URL)
        logger.debug(f'打开登录页面：{LOGIN_URL}')

        # 输入用户名
        self.input_text(self.username_locator, username)
        logger.debug(f'输入用户名：{username}')

        # 输入密码
        self.input_text(self.password_locator, password)
        logger.debug('输入密码：***')

        # 点击登录按钮
        self.click(self.login_button_locator)
        logger.info('点击登录按钮，登录操作完成')


if __name__ == '__main__':
    """
    调试入口：直接运行此文件可执行登录测试
    """
    login = LoginPage()
    login.login('admin_01', 'Mugroup123*')
    time.sleep(3)
