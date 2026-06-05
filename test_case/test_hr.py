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
        from tools.logs import logger

        # 执行搜索操作
        self.HRPage.search_success(
            data.get("username"),
            data.get("password"),
            data.get("phone")
        )

        # 显式等待：等待搜索结果表格出现
        # 表格行定位（根据实际页面调整）
        result_row_locator = ('css', '.ant-table-row, .search-result-item')
        result_element = self.HRPage.wait_element_visible(result_row_locator, timeout=10)

        # 断言1：必须搜索到结果（表格行可见）
        assert result_element is not None, '未搜索到任何结果（表格行未出现）'

        # 断言2：预期结果与实际一致
        assert data.get('expected') == '已搜索出应聘者1', \
            f'预期结果与实际不符：期望 [{data.get("expected")}]'

        # 搜索成功后截图
        self.HRPage.screenshot()
        logger.info('HR 搜索成功场景测试通过')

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
        from tools.logs import logger

        # 执行搜索操作
        self.HRPage.search_success(
            data.get("username"),
            data.get("password"),
            data.get("phone")
        )

        # 显式等待：等待"无数据"占位元素出现（如 ant-table-placeholder）
        # Ant Design 表格无数据时显示 .ant-table-placeholder
        empty_locator = ('css', '.ant-table-placeholder, .ant-empty-description, .no-data')
        empty_element = self.HRPage.wait_element_visible(empty_locator, timeout=10)

        # 断言1：必须显示"无数据"提示
        assert empty_element is not None, '搜索结果应为空但显示了数据行'

        # 断言2：预期结果与实际一致
        assert data.get('expected') == '未搜索出应聘者', \
            f'预期结果与实际不符：期望 [{data.get("expected")}]'

        logger.info('HR 搜索失败场景测试通过')


if __name__ == '__main__':
    pytest.main(['-sv', __file__])
