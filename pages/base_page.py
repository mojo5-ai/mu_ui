"""
页面对象基类模块

提供所有页面对象的基类，封装了 Selenium WebDriver 的常用操作。
遵循 Page Object 设计模式，将页面元素的定位和操作封装在页面类中。

主要功能：
    - 元素定位（支持 ID、NAME、XPath、CSS 等 8 种定位方式）
    - 元素操作（点击、输入、获取文本等）
    - 浏览器操作（前进、后退、刷新、截图等）
    - 弹框处理（Alert、Confirm、Prompt）
    - Frame/iframe 切换
    - 窗口切换
    - JavaScript 执行
    - 页面截图

使用示例：
    class LoginPage(BasePage):
        # 继承 BasePage 获取所有基础方法

        username_input = ('id', 'username')
        password_input = ('id', 'password')
        submit_btn = ('id', 'submit')

        def login(self, username, password):
            self.input_text(self.username_input, username)
            self.input_text(self.password_input, password)
            self.click(self.submit_btn)
"""

import inspect
import os.path
import time
from typing import Tuple, Optional, List
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import NoSuchElementException, TimeoutException
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.remote.webdriver import WebDriver

from common.browser_init import BrowserInit
from common.paths import SCREENSHOT_DIR
from tools.logs import logger


class BasePage(BrowserInit):
    """
    页面对象基类

    继承自 BrowserInit，共享浏览器驱动实例。
    提供常用的页面元素操作方法。

    支持的定位方式：
        - id: 通过元素 ID 定位
        - name: 通过元素 name 属性定位
        - class: 通过元素 class 属性定位
        - tag: 通过 HTML 标签名定位
        - xpath: 通过 XPath 表达式定位
        - css: 通过 CSS 选择器定位
        - link: 通过链接文本定位（精确匹配）
        - plink: 通过链接文本定位（部分匹配）
    """

    def quit(self) -> None:
        """
        关闭浏览器并结束 WebDriver 会话
        """
        self.driver.quit()
        logger.info('关闭浏览器')

    def get(self, url: str) -> None:
        """
        打开指定 URL

        参数：
            url: 要打开的网页地址
        """
        self.driver.get(url)
        logger.info(f'打开浏览器：{url}')

    def current_url(self) -> str:
        """
        获取当前页面的 URL

        返回：
            当前页面的 URL 字符串
        """
        logger.info(f'获取当前网址：{self.driver.current_url}')
        return self.driver.current_url

    def wait_url_change(self, old_url: str, timeout: int = 10) -> bool:
        """
        显式等待 URL 发生变化

        用于替代 time.sleep(2)，等待登录/跳转完成。
        在多线程/慢网络环境下，比固定 sleep 更稳定。

        参数：
            old_url: 跳转前的 URL，函数会等待 URL 不等于该值
            timeout: 等待超时时间（秒），默认 10 秒

        返回：
            True  - URL 发生变化（跳转完成）
            False - 超时 URL 仍未变化
        """
        try:
            from selenium.webdriver.support.ui import WebDriverWait
            WebDriverWait(self.driver, timeout).until(EC.url_changes(old_url))
            logger.info(f'URL 已变化：{old_url} -> {self.driver.current_url}')
            return True
        except TimeoutException:
            logger.error(f'等待 URL 变化超时（{timeout}s），当前 URL: {self.driver.current_url}')
            return False

    def wait_url_contains(self, keyword: str, timeout: int = 10) -> bool:
        """
        显式等待 URL 包含指定关键字

        适用于登录后等待跳转到特定路径（如 /home、/dashboard）。

        参数：
            keyword: URL 中需要包含的关键字
            timeout: 等待超时时间（秒），默认 10 秒

        返回：
            True  - URL 包含关键字
            False - 超时仍未包含
        """
        try:
            from selenium.webdriver.support.ui import WebDriverWait
            WebDriverWait(self.driver, timeout).until(EC.url_contains(keyword))
            logger.info(f'URL 已包含关键字 [{keyword}]: {self.driver.current_url}')
            return True
        except TimeoutException:
            logger.error(f'等待 URL 包含 [{keyword}] 超时（{timeout}s），当前 URL: {self.driver.current_url}')
            return False

    def wait_element_visible(self, locator: Tuple[str, str], timeout: int = 10):
        """
        显式等待元素可见

        参数：
            locator: 元素定位元组
            timeout: 等待超时时间（秒）

        返回：
            元素可见时返回 WebElement，超时返回 None
        """
        try:
            from selenium.webdriver.support.ui import WebDriverWait
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            logger.info(f'元素已可见：{locator}')
            return element
        except TimeoutException:
            logger.error(f'等待元素可见超时（{timeout}s）：{locator}')
            return None

    @staticmethod
    def locator_method(locator: Tuple[str, str]) -> Tuple[str, str]:
        """
        将定位元组转换为 Selenium 的定位方式

        参数：
            locator: 定位元组，格式为 (定位类型, 定位值)
                    例如：('id', 'username') 或 ('xpath', '//button[@id="submit"]')

        返回：
            Selenium 定位元组 (By.XXX, value)

        支持的定位类型：
            - 'id': 元素 ID
            - 'name': name 属性
            - 'class': class 属性
            - 'tag': HTML 标签名
            - 'xpath': XPath 表达式
            - 'css': CSS 选择器
            - 'link': 链接文本（精确匹配）
            - 'plink': 链接文本（部分匹配）

        异常：
            ValueError: 当定位类型不支持时抛出
        """
        key, value = locator
        if key == 'id':
            by = By.ID
        elif key == 'name':
            by = By.NAME
        elif key == 'class':
            by = By.CLASS_NAME
        elif key == 'tag':
            by = By.TAG_NAME
        elif key == 'xpath':
            by = By.XPATH
        elif key == 'css':
            by = By.CSS_SELECTOR
        elif key == 'link':
            by = By.LINK_TEXT
        elif key == 'plink':
            by = By.PARTIAL_LINK_TEXT
        else:
            logger.error(f'不支持的定位方式：{locator}')
            raise ValueError(f'不支持的定位方式：{key}')
        return by, value

    def _find_element(self, locator: Tuple[str, str]) -> Optional[WebElement]:
        """
        查找单个可交互的元素（带显式等待）

        使用 element_to_be_clickable 等待，确保元素不仅存在于 DOM 中，
        而且可见且可操作（如可点击、可输入）。

        参数：
            locator: 定位元组 (定位类型, 定位值)

        返回：
            找到的 WebElement 对象，若超时则返回 None
        """
        by, value = self.locator_method(locator)
        try:
            # element_to_be_clickable 等待元素可见且可操作
            # 比 presence_of_element_located 更严格，避免 element not interactable 错误
            return self.wait.until(EC.element_to_be_clickable((by, value)))
        except TimeoutException:
            logger.error(f'元素未找到或不可交互：{locator}')
            return None

    def _find_elements(self, locator: Tuple[str, str]) -> List[WebElement]:
        """
        查找多个元素（带显式等待）

        参数：
            locator: 定位元组 (定位类型, 定位值)

        返回：
            找到的 WebElement 列表，若超时则返回空列表
        """
        by, value = self.locator_method(locator)
        try:
            # presence_of_all_elements_located 等待所有相同元素都存在于 DOM
            # 注意：此方法不检查元素是否可见，适用于批量查找场景
            return self.wait.until(EC.presence_of_all_elements_located((by, value)))
        except TimeoutException:
            logger.error(f'元素未找到：{locator}')
            return []

    def click(self, locator: Tuple[str, str]) -> None:
        """
        点击元素

        参数：
            locator: 定位元组
        """
        element = self._find_element(locator)
        if element:
            element.click()
            logger.info(f'点击元素：{locator}')

    def double_click(self, locator: Tuple[str, str]) -> None:
        """
        双击元素

        参数：
            locator: 定位元组
        """
        if self.is_visible(locator):
            ele = self._find_element(locator)
            if ele:
                ActionChains(self.driver).double_click(ele).perform()

    def move_to_element(self, locator: Tuple[str, str]) -> None:
        """
        鼠标悬停到元素上

        参数：
            locator: 定位元组
        """
        element = self._find_element(locator)
        if element:
            ActionChains(self.driver).move_to_element(element).perform()
            logger.info(f'鼠标指向元素{locator}')

    def right_click(self, locator: Tuple[str, str]) -> None:
        """
        右键点击元素（弹出上下文菜单）

        参数：
            locator: 定位元组
        """
        element = self._find_element(locator)
        if element:
            ActionChains(self.driver).context_click(element).perform()
            logger.info(f'元素右击：{locator}')

    def drag_and_drop(self, locator: Tuple[str, str], target_locator: Tuple[str, str]) -> None:
        """
        拖拽元素到目标位置

        参数：
            locator: 要拖拽的元素定位
            target_locator: 目标位置的元素定位
        """
        element = self._find_element(locator)
        target_element = self._find_element(target_locator)
        if element and target_element:
            ActionChains(self.driver).drag_and_drop(element, target_element).perform()
            logger.info(f'把元素:{locator},拖至元素:{target_locator}')

    def enter(self, locator: Tuple[str, str]) -> None:
        """
        在输入框中按回车键

        参数：
            locator: 输入框定位元组
        """
        element = self._find_element(locator)
        if element:
            element.send_keys(Keys.ENTER)
            logger.info(f'输入框输入内容并确认：{locator}')

    def input_text(self, locator: Tuple[str, str], text: str, clear_first: bool = True) -> None:
        """
        向输入框输入文本

        参数：
            locator: 输入框定位元组
            text: 要输入的文本
            clear_first: 是否先清空输入框，默认 True
        """
        ele = self._find_element(locator)
        if ele:
            if clear_first:
                ele.clear()
            ele.send_keys(text)
            logger.info(f'输入文本：{text}')

    def get_text(self, locator: Tuple[str, str]) -> str:
        """
        获取元素的文本内容

        参数：
            locator: 元素定位元组

        返回：
            元素的文本内容，若元素不存在则返回空字符串
        """
        element = self._find_element(locator)
        if element:
            el_text = element.text
            logger.info(f'获取文本：{el_text}')
            return el_text
        return ''

    def is_visible(self, locator: Tuple[str, str]) -> bool:
        """
        检查元素是否可见

        参数：
            locator: 元素定位元组

        返回：
            元素可见返回 True，不可见或不存在返回 False
        """
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            logger.info(f'元素可见：{locator}')
            return True
        except (NoSuchElementException, TimeoutException):
            logger.info(f'元素不可见：{locator}')
            return False

    def alert_text(self) -> str:
        """
        获取 Alert/Confirm/Prompt 弹框的文本

        返回：
            弹框中的文本内容
        """
        alert_text = self.driver.switch_to.alert.text
        logger.info(f'获取弹框文本：{alert_text}')
        return alert_text

    def alert_accept(self) -> None:
        """
        确认/接受 Alert 弹框
        """
        logger.info('确认,接受弹框')
        self.driver.switch_to.alert.accept()

    def alert_dismiss(self) -> None:
        """
        取消/关闭 Alert 弹框
        """
        logger.info('取消,关闭弹框')
        self.driver.switch_to.alert.dismiss()

    def get_attribute(self, locator: Tuple[str, str], attribute: str) -> str:
        """
        获取元素的属性值

        参数：
            locator: 元素定位元组
            attribute: 属性名（如 'href', 'src', 'class' 等）

        返回：
            属性的值，若元素不存在则返回空字符串
        """
        element = self._find_element(locator)
        if element:
            attr_value = element.get_attribute(attribute)
            logger.info(f'获取元素的属性值：{attr_value}')
            return attr_value or ''
        return ''

    def into_frame(self, locator: Tuple[str, str]) -> None:
        """
        进入 iframe/frame

        参数：
            locator: iframe 定位元组
        """
        if self.is_visible(locator):
            self.driver.switch_to.frame(self._find_element(locator))
            logger.info(f'进入frame：{locator}')
        else:
            logger.error(f'元素不可见：{locator}')

    def out_frame(self) -> None:
        """
        退出 iframe，回到主文档
        """
        self.driver.switch_to.default_content()
        logger.info('退出frame')

    def switch_to_window(self, window_name: str) -> None:
        """
        切换到指定标题的窗口

        参数：
            window_name: 目标窗口的标题
        """
        all_handles = self.driver.window_handles
        for handle in all_handles:
            self.driver.switch_to.window(handle)
            if self.driver.title == window_name:
                logger.info(f'切换到指定窗口：{window_name}')
                break

    def execute_js(self, script: str) -> None:
        """
        执行 JavaScript 代码

        参数：
            script: JavaScript 代码字符串
        """
        self.driver.execute_script(script)
        logger.info(f'执行JS：{script}')

    def scroll_element(self, locator: Tuple[str, str]) -> None:
        """
        滚动页面使元素可见（将元素滚动到视口内）

        参数：
            locator: 元素定位元组
        """
        script = "return arguments[0].scrollIntoView();"
        element = self._find_element(locator)
        if element:
            self.driver.execute_script(script, element)
            logger.info(f'滚动至元素：{locator}')

    def scroll_top(self) -> None:
        """
        滚动到页面顶部
        """
        self.execute_js("window.scrollTo(document.body.scrollHeight,0)")
        logger.info('滚动至顶部')

    def scroll_bottom(self) -> None:
        """
        滚动到页面底部
        """
        self.execute_js("window.scrollTo(0,document.body.scrollHeight)")
        logger.info('滚动至底部')

    def back(self) -> None:
        """
        返回上一页（浏览器后退）
        """
        self.driver.back()
        logger.info('返回上一页')

    def forward(self) -> None:
        """
        前进到下一页（浏览器前进）
        """
        self.driver.forward()
        logger.info('前进到下一页')

    def refresh(self) -> None:
        """
        刷新当前页面
        """
        self.driver.refresh()
        logger.info('刷新页面')

    def screenshot(self, file_path: str = SCREENSHOT_DIR, info: str = '_') -> None:
        """
        截取当前页面截图并保存

        参数：
            file_path: 截图保存目录，默认为 SCREENSHOT_DIR
            info: 附加信息（用于文件名），默认为 '_'

        截图文件名格式：
            {类名}@{测试方法名}{时间戳}.png
            例如：LoginPage@test_login_2024-08-19_14-30-25.png
        """
        try:
            classname = self.__class__.__name__
            # 获取调用者的测试方法名
            test_case_name = inspect.stack()[1][3]
            test_case_name = test_case_name.replace('<', '').replace('>', '')
            print(test_case_name)

            # 确保目录存在
            if not os.path.exists(file_path):
                os.makedirs(file_path)

            # 生成截图文件名
            file_name = f"{classname}@{test_case_name}{time.strftime('%Y-%m-%d_%H-%M-%S')}.png"
            filepath = os.path.join(file_path, file_name)
            self.driver.save_screenshot(filepath)
            logger.info(f'截图保存路径：{filepath}')
        except OSError as e:
            logger.error(f"文件路径创建失败：{e}")
        except Exception as e:
            logger.error(f"保存截图时发生错误：{e}")


if __name__ == '__main__':
    # 测试代码：验证页面操作功能
    input_box_locator = ('id', 'chat-textarea')
    input_box_value = 'CSDN'

    driver = BasePage()
    try:
        driver.get('https://www.baidu.com')
        driver.input_text(input_box_locator, input_box_value)
        print(input_box_locator)
        time.sleep(3)
        driver.enter(input_box_locator)
        time.sleep(2)
        driver.screenshot()
        time.sleep(2)
        print('测试完成')

    except NoSuchElementException as e:
        print(f"错误：元素未找到 - {e}")
    except Exception as e:
        print(f"错误：{e}")
    finally:
        driver.quit()
