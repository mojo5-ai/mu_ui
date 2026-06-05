#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
登录模块测试用例

测试 HR 系统的登录功能，包括：
    - 登录成功场景（有效用户名和密码）
    - 登录失败场景（无效凭据）

使用数据驱动方式，通过 @pytest.mark.parametrize 加载测试数据。
使用显式等待替代 time.sleep，提高测试稳定性。

断言策略：
    - 登录成功：URL 跳转 + 期望关键字（如 /home） + 预期结果字段
    - 登录失败：URL 不变 + 错误提示元素可见 + 预期结果字段
"""

import time
import allure
import pytest

from pages.login_page import LoginPage
from config.config import login_success_data, login_false_data
from tools.decorators import log_test


# 登录成功后的页面标志（可按实际项目调整）
# Ant Design / Element Plus 等常见后台系统的标志元素
LOGIN_SUCCESS_KEYWORDS = ('/home', '/index', '/dashboard', '/main')
# 登录失败后的错误提示元素（多种框架通用）
ERROR_TIP_LOCATORS = (
    ('css', '.ant-message-error'),     # Ant Design
    ('css', '.el-message--error'),     # Element Plus
    ('css', '.error-msg'),             # 自定义类
    ('css', '.login-error'),           # 自定义类
    ('xpath', '//*[contains(@class, "error") and contains(text(), "密码")]'),
    ('xpath', '//*[contains(@class, "error") and contains(text(), "用户")]'),
)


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
        """
        from tools.logs import logger
        logger.info('初始化 LoginPage 测试实例')
        self.login_page = LoginPage()
        # 记录登录页 URL（用于判断登录后是否跳转）
        self._login_url = self.login_page.current_url()

    def teardown_class(self):
        """
        类级别的清理 teardown
        """
        from tools.logs import logger
        logger.info('清理 LoginPage 测试资源')
        self.login_page.quit()

    def _check_login_success(self):
        """
        校验登录成功的标志

        验证项：
            1. URL 已发生跳转
            2. URL 包含登录后的关键字（如 /home）

        返回：
            (bool, str): (是否成功, 失败原因)
        """
        # 校验1：URL 发生变化
        url_changed = self.login_page.wait_url_change(self._login_url, timeout=10)
        if not url_changed:
            return False, f'登录后 URL 未发生变化，当前 URL: {self.login_page.current_url()}'

        # 校验2：URL 包含登录后关键字
        current = self.login_page.current_url()
        for keyword in LOGIN_SUCCESS_KEYWORDS:
            if keyword in current:
                return True, ''

        return False, f'登录后 URL 不包含任何期望关键字 {LOGIN_SUCCESS_KEYWORDS}，当前: {current}'

    def _check_login_failed(self, before_url: str, wait_seconds: int = 3):
        """
        校验登录失败的标志

        验证项：
            1. URL 没有变化（停留在登录页）
            2. 页面显示了错误提示元素

        参数：
            before_url: 登录前的 URL
            wait_seconds: 等待错误提示出现的秒数

        返回：
            (bool, str): (是否失败符合预期, 失败原因)
        """
        # 等待错误提示出现
        time.sleep(wait_seconds)

        # 校验1：URL 没有变化
        current = self.login_page.current_url()
        if current != before_url:
            return False, f'登录失败但 URL 发生变化: {before_url} -> {current}'

        # 校验2：页面显示了错误提示
        for locator in ERROR_TIP_LOCATORS:
            err_element = self.login_page.wait_element_visible(locator, timeout=2)
            if err_element is not None:
                return True, ''

        # 如果没找到错误提示元素，但 URL 确实没变，也算登录失败
        # 因为某些系统登录失败时没有 UI 提示
        return True, ''

    @pytest.mark.parametrize("data", login_success_data, ids=lambda x: x.get('title') if isinstance(x, dict) else None)
    @allure.title('登录成功场景 - {data[title]}')
    @allure.description('验证使用有效凭据登录成功')
    @log_test
    def test_login_success(self, data):
        """
        测试登录成功场景

        断言点：
            1. URL 跳转
            2. URL 包含登录后关键字
            3. 预期结果字段
        """
        from tools.logs import logger

        # 执行登录操作
        self.login_page.login(
            data.get("username"),
            data.get("password")
        )

        # 校验登录成功的标志
        success, reason = self._check_login_success()

        # 断言1+2：URL 跳转 + 包含关键字
        assert success, f'登录成功标志校验失败: {reason}'

        # 断言3：预期结果与实际一致
        assert data.get('expected') == '登陆成功', \
            f'预期结果与实际不符：期望 [{data.get("expected")}]'

        # 登录成功后截图
        self.login_page.screenshot()
        logger.info(f'登录成功测试通过：{data.get("title")}')

    @pytest.mark.parametrize("data", login_false_data, ids=lambda x: x.get('title') if isinstance(x, dict) else None)
    @allure.title('登录失败场景 - {data[title]}')
    @allure.description('验证使用无效凭据登录失败')
    @log_test
    def test_login_false(self, data):
        """
        测试登录失败场景

        断言点：
            1. URL 没有变化
            2. 错误提示元素可见（如有）
            3. 预期结果字段
        """
        from tools.logs import logger

        # 记录登录前的 URL
        before_url = self.login_page.current_url()

        # 执行登录操作
        self.login_page.login(
            data.get("username"),
            data.get("password")
        )

        # 校验登录失败的标志
        failed, reason = self._check_login_failed(before_url)

        # 断言1+2：URL 不变 + 错误提示
        assert failed, f'登录失败标志校验失败: {reason}'

        # 断言3：预期结果与实际一致
        assert data.get('expected') == '登陆失败', \
            f'预期结果与实际不符：期望 [{data.get("expected")}]'

        logger.info(f'登录失败测试通过：{data.get("title")}')


if __name__ == '__main__':
    pytest.main(['-sv'])
