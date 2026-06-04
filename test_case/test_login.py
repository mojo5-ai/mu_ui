#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
登录模块测试用例

测试 HR 系统的登录功能，包括：
    - 登录成功场景（有效用户名和密码）
    - 登录失败场景（无效凭据）

使用数据驱动方式，通过 @pytest.mark.parametrize 加载测试数据。

类级别的 setup/teardown 管理浏览器生命周期，
所有测试方法共享同一个浏览器会话以提高效率。
"""

import time
import allure
import pytest

from pages.login_page import LoginPage
from config.config import login_success_data, login_false_data
from tools.decorators import log_test


@allure.feature('登录模块')
@allure.story('用户登录功能')
class TestLogin:
    """
    登录功能测试类

    使用类级别的 setup/teardown 管理浏览器生命周期。
    每个测试方法执行前后会自动调用相关 fixture。
    """

    def setup_class(self):
        """
        类级别的初始化 setup

        在类中所有测试方法执行前创建 LoginPage 实例，
        共享同一个浏览器会话，提高测试效率。
        """
        from tools.logs import logger
        logger.info('初始化 LoginPage 测试实例')
        self.login_page = LoginPage()

    def teardown_class(self):
        """
        类级别的清理 teardown

        在类中所有测试方法执行完毕后关闭浏览器，
        释放系统资源。
        """
        from tools.logs import logger
        logger.info('清理 LoginPage 测试资源')
        self.login_page.quit()

    @pytest.mark.parametrize("data", login_success_data, ids=lambda x: x.get('title') if isinstance(x, dict) else None)
    @allure.title('登录成功场景 - {data[title]}')
    @allure.description('验证使用有效凭据登录成功')
    @log_test
    def test_login_success(self, data):
        """
        测试登录成功场景

        参数化数据驱动测试，验证不同有效凭据的登录结果。

        参数：
            data: 测试数据字典，包含 username、password、expected 等字段
        """
        # 执行登录操作
        self.login_page.login(
            data.get("username"),
            data.get("password")
        )

        # 等待页面响应
        time.sleep(2)

        # 使用 pytest 标准断言
        assert data.get('expected') == '登陆成功', \
            f'预期结果与实际不符：期望 [{data.get("expected")}]'

        # 登录成功后截图
        self.login_page.screenshot()

    @pytest.mark.parametrize("data", login_false_data, ids=lambda x: x.get('title') if isinstance(x, dict) else None)
    @allure.title('登录失败场景 - {data[title]}')
    @allure.description('验证使用无效凭据登录失败')
    @log_test
    def test_login_false(self, data):
        """
        测试登录失败场景

        参数化数据驱动测试，验证无效凭据的登录结果。

        参数：
            data: 测试数据字典，包含 username、password、expected 等字段
        """
        # 执行登录操作
        self.login_page.login(
            data.get("username"),
            data.get("password")
        )

        # 等待页面响应
        time.sleep(2)

        # 使用 pytest 标准断言
        assert data.get('expected') == '登陆失败', \
            f'预期结果与实际不符：期望 [{data.get("expected")}]'


if __name__ == '__main__':
    pytest.main(['-sv'])
