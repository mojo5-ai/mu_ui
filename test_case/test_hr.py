#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HR 模块测试用例

包含 HR 搜索功能的成功和失败场景测试。
使用 pytest 参数化实现数据驱动测试。

测试内容：
    - test_hr_search_success: 验证有效数据能搜索到应聘者
    - test_hr_search_false: 验证无效数据搜索结果为空

使用方式：
    pytest -v test_case/test_hr.py
"""

import time
import allure
import pytest

from pages.hr_page import HRPage
from config.config import hr_search_success_data, hr_search_false_data
from tools.decorators import log_test


@allure.feature('HR管理模块')
@allure.story('应聘者搜索功能')
class TestHR:
    """
    HR 模块测试类

    使用类级别的 setup/teardown 管理浏览器生命周期。
    每个测试方法执行前后会自动调用相关 fixture。
    """

    def setup_class(self):
        """
        类级别的初始化 setup

        在类中所有测试方法执行前创建 HRPage 实例，
        共享同一个浏览器会话，提高测试效率。
        """
        from tools.logs import logger
        logger.info('初始化 HRPage 测试实例')
        self.HRPage = HRPage()

    def teardown_class(self):
        """
        类级别的清理 teardown

        在类中所有测试方法执行完毕后关闭浏览器，
        释放系统资源。
        """
        from tools.logs import logger
        logger.info('清理 HRPage 测试资源')
        self.HRPage.quit()

    @pytest.mark.parametrize("data", hr_search_success_data, ids=lambda x: x.get('title') if isinstance(x, dict) else None)
    @allure.title('搜索成功场景 - {data[title]}')
    @allure.description('验证使用有效数据搜索应聘者成功')
    @log_test
    def test_hr_search_success(self, data):
        """
        测试 HR 搜索成功场景

        参数化数据驱动测试，验证不同有效数据组合的搜索结果。

        参数：
            data: 测试数据字典，包含 username、password、phone、expected 等字段
        """
        # 执行搜索操作
        self.HRPage.search_success(
            data.get("username"),
            data.get("password"),
            data.get("phone")
        )

        # 等待页面响应
        time.sleep(2)

        # 使用 pytest 标准断言
        assert data.get('expected') == '已搜索出应聘者1', \
            f'预期结果与实际不符：期望 [{data.get("expected")}]'

    @pytest.mark.parametrize("data", hr_search_false_data, ids=lambda x: x.get('title') if isinstance(x, dict) else None)
    @allure.title('搜索失败场景 - {data[title]}')
    @allure.description('验证使用无效数据搜索结果为空')
    @log_test
    def test_hr_search_false(self, data):
        """
        测试 HR 搜索失败场景

        参数化数据驱动测试，验证无效数据组合的搜索结果。

        参数：
            data: 测试数据字典，包含 username、password、phone、expected 等字段
        """
        # 执行搜索操作
        self.HRPage.search_success(
            data.get("username"),
            data.get("password"),
            data.get("phone")
        )

        # 等待页面响应
        time.sleep(2)

        # 使用 pytest 标准断言
        assert data.get('expected') == '未搜索出应聘者', \
            f'预期结果与实际不符：期望 [{data.get("expected")}]'


if __name__ == '__main__':
    pytest.main(['-sv', __file__])
