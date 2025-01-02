#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# author: jamin
# date: 2024/8/5
# description: UI Python script.
import time
import allure
import pytest
from pages.login_page import LoginPage
from config.config import login_success_data, login_false_data



class TestLogin:
    """
    test_login_success: 测试登录成功
    test_login_fail: 测试登录失败
    """
    def setup_class(self):
        self.login_page=LoginPage()

    # @pytest.mark.order(1)
    @allure.title('登录模块')
    @allure.description('登录成功')
    @pytest.mark.parametrize("data",login_success_data)
    def test_login_success(self, data):
        print(data.get('title'))
        self.login_page.login(data.get("username"), data.get("password"))
        assert data.get('expected') == '登陆成功'
        time.sleep(2)
        self.login_page.screenshot()


    # @pytest.mark.order(2)
    @allure.title('登录模块')
    @allure.description('登录失败')
    @pytest.mark.parametrize("data",login_false_data)
    def test_login_false(self, data):
        print(data.get('title'))
        self.login_page.login(data.get("username"), data.get("password"))
        assert data.get('expected') == '登陆失败'


if __name__ == '__main__':
    pytest.main(['-sv'])
