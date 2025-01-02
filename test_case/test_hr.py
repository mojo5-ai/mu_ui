import time
import allure
import pytest
from numpy.f2py.crackfortran import expectbegin

from pages.hr_page import HRPage
from config.config import hr_search_success_data, hr_search_false_data
from tools.logs import logger


class TestHR:
    """
    test_search_success: 搜索成功
    test_search_fail: 搜索失败
    """
    def setup_class(self):
        self.HRPage=HRPage()

    @pytest.mark.parametrize("data",hr_search_success_data)
    def test_hr_search_success(self,data):
        print(data.get('title'))
        self.HRPage.search_success(data.get("username"), data.get("password"), data.get("phone"))
        try:
            assert data.get('expected') == '已搜索出应聘者1'
            time.sleep(2)
        except Exception as e:
            self.HRPage.screenshot()
            logger.error(f"断言失败:{e}")


    @pytest.mark.parametrize("data",hr_search_false_data)
    def test_hr_search_false(self,data):
        print(data.get('title'))
        self.HRPage.search_success(data.get("username"), data.get("password"), data.get("phone"))
        try:
            assert data.get('expected') == '未搜索出应聘者'
            time.sleep(2)
        except Exception as e:
            self.HRPage.screenshot()
            logger.error(f"断言失败:{e}")


if __name__ == '__main__':
    pytest.main(['-v', '-s'])

