#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# author: jamin
# date: 2024/8/5
# description: UI Python script.
import time
from common.url import LOGIN_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    """
    Login page.
    """
    username_locator = ('id', 'loginId')
    password_locator = ('id', 'password')
    login_button_locator = ('class', 'ant-btn-lg')

    def login(self, username, password):
        """
        登录页面
        :param username: 用户名
        :param password: 密码
        Login.
        """
        self.get(LOGIN_URL)
        self.input_text(self.username_locator, username)
        self.input_text(self.password_locator, password)
        self.click(self.login_button_locator)


        # print('登陆成功了！！！')
        # return self.get_text(('id', 'user-name'))


if __name__ == '__main__':
    login = LoginPage()
    login.login('admin_01', 'Mugroup123*')
    time.sleep(3)
