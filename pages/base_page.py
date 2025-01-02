import inspect
import os.path
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import NoSuchElementException, TimeoutException
from selenium.webdriver import Keys, ActionChains

from common.browser_init import BrowserInit
from common.paths import *
from tools.logs import logger


class BasePage(BrowserInit):
    """
    继承BrowserInit类，用于初始化浏览器驱动:
        1. 配置Chrome启动选项
        2. 指定 Chrome 的二进制文件位置
        3. 可选配置：
            - Chrome以无头模式运行
            - 运行在无沙盒模式
            - 禁用开发者shm使用
            - 执行完脚本不关闭浏览器
        4. 设置ChromeDriver路径
        5. 初始化WebDriver实例
    """

    # def __init__(self, driver='Chrome', headless=False, sandbox=False, shm=False, detach=False):
    #
    #     if driver == 'Chrome':
    #         # chrome配置项
    #         # 初始化Chrome选项
    #         chrome_options = Options()
    #         if headless:
    #             chrome_options.add_argument('--headless')
    #         if sandbox:
    #             chrome_options.add_argument('--no-sandbox')
    #         if shm:
    #             chrome_options.add_argument('--disable-dev-shm-usage')
    #         if detach:
    #             chrome_options.add_experimental_option('detach', True)
    #
    #         # 初始化Chrome选项
    #         # chrome_options = self._configure_chrome_options(headless, sandbox, shm, detach)
    #
    #         # 设置Chrome浏览器二进制文件位置
    #         chrome_options.binary_location = CHROMEBROWSER_DIR
    #         # 初始化Chrome驱动服务
    #         service = Service(executable_path=CHROMEDRIVER_DIR)
    #         # 使用配置初始化WebDriver实例
    #         self.driver = webdriver.Chrome(service=service, options=chrome_options)
    #     elif driver == 'Firefox':
    #         pass
    #     elif driver == 'Edge' or driver == 'IE':
    #         pass
    #     else:
    #         logger.error('不支持的浏览器')
    #         raise Exception('不支持的浏览器')
    #
    #     self.wait = WebDriverWait(self.driver, 10)
    #     # self.driver.implicit_wait = 10
    #     # 最大化窗口
    #     self.driver.maximize_window()
    #     logger.info('初始化浏览器')
    #
    # # def __del__(self):
    # #     self.driver.quit()
    # #     print('关闭浏览器')
    #
    # # def _configure_chrome_options(self, headless, sandbox, shm, detach):
    # #     # chrome配置项
    # #     chrome_options = Options()
    # #     if headless:
    # #         chrome_options.add_argument('--headless')
    # #     if sandbox:
    # #         chrome_options.add_argument('--no-sandbox')
    # #     if shm:
    # #         chrome_options.add_argument('--disable-dev-shm-usage')
    # #     if detach:
    # #         chrome_options.add_experimental_option('detach', True)
    # #     return chrome_options


    def quit(self):
        self.driver.quit()
        logger.info('关闭浏览器')

    def get(self, url):
        """打开浏览器"""
        self.driver.get(url)
        logger.info(f'打开浏览器：{url}')

    def current_url(self):
        """获取当前页面的URL"""
        logger.info(u'获取当前网址：%s' % self.driver.current_url)
        return self.driver.current_url

    @staticmethod
    def locator_method(locator):
        """
        定位单个元素，返回WebElement对象。
        :param locator: 元素定位元组，如(By.ID, 'element_id')
        :return: WebElement对象
        """
        key, value = locator
        if key == 'id':
            by = By.ID
            return by, value
        elif key == 'name':
            by = By.NAME
            # print(by)
            return by, value
        elif key == 'class':
            by = By.CLASS_NAME
            return by, value
        elif key == 'tag':
            by = By.TAG_NAME
            return by, value
        elif key == 'xpath':
            by = By.XPATH
            return by, value
        elif key == 'css':
            by = By.CSS_SELECTOR
            return by, value
        elif key == 'link':
            by = By.LINK_TEXT
            return by, value
        elif key == 'plink':
            by = By.PARTIAL_LINK_TEXT
            return by, value
        else:
            logger.error(f'不支持的定位方式：{locator}')
            # return None

    def _find_element(self, locator):
        """
        定位单个元素，返回WebElement对象。
        :param locator: 元素定位元组，如(By.ID, 'element_id')
        :return: WebElement对象
        """

        by, value = self.locator_method(locator)
        try:
            return self.wait.until(EC.presence_of_element_located((by, value)))
        except TimeoutException:
            logger.error(f'元素未找到：{locator}')

    def _find_elements(self, locator):
        """查找多个元素"""
        by, value = self.locator_method(locator)
        try:
            return self.wait.until(EC.presence_of_all_elements_located((by, value)))
        except TimeoutException:
            logger.error(f'元素未找到：{locator}')

    def click(self, locator):
        """点击元素"""
        self._find_element(locator).click()
        logger.info(f'点击元素：{locator}')

    def double_click(self, locator):
        """双击"""
        if self.is_visible(locator):
            ele = self._find_element(locator)
            ActionChains(self.driver).double_click(ele).perform()
        else:
            logger.error(f'元素不可见：{locator}')

    def move_to_element(self, locator):
        """鼠标指向元素"""
        element = self._find_element(locator)
        ActionChains(self.driver).move_to_element(element).perform()
        logger.info(f'鼠标指向元素{locator}')

    def right_click(self, locator):
        """鼠标右击元素"""
        element = self._find_element(locator)
        ActionChains(self.driver).context_click(element).perform()
        logger.info(f'元素右击：{locator}')

    def drag_and_drop(self, locator, target_locator):
        """
        拖动一个元素到另一个元素位置
        :param locator: 要拖动元素的定位
        :param target_locator: 目标位置元素的定位
        """
        element = self._find_element(locator)
        target_element = self._find_element(target_locator)
        ActionChains(self.driver).drag_and_drop(element, target_element).perform()
        logger.info(f'把元素:{locator},拖至元素:{target_locator}')

    def enter(self, locator):
        """输入框输入内容并确认"""
        # locator = self.locator_method(locator)
        self._find_element(locator).send_keys(Keys.ENTER)
        logger.info(f'输入框输入内容并确认：{locator}')

    def input_text(self, locator, text, clear_first=True):
        """在输入框中输入文本"""
        ele = self._find_element(locator)
        if clear_first:
            ele.clear()
        ele.send_keys(text)
        logger.info(f'输入文本：{text}')

    def get_text(self, locator):
        """获取元素的文本内容"""
        el_text = self._find_element(locator).text
        logger.info(f'获取文本：{el_text}')
        return el_text

    def is_visible(self, locator):
        """判断元素是否可见"""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            logger.info(f'元素可见：{locator}')
            return True
        except (NoSuchElementException, TimeoutException):
            logger.info(f'元素不可见：{locator}')
            return False

    def alert_text(self):
        """获取弹框文本"""
        alert_text = self.driver.switch_to.alert.text
        logger.info(f'获取弹框文本：{alert_text}')
        return alert_text

    def alert_accept(self):
        """确认,接受弹框"""
        logger.info('确认,接受弹框')
        self.driver.switch_to.alert.accept()

    def alert_dismiss(self):
        """取消,关闭弹框"""
        logger.info('取消,关闭弹框')
        self.driver.switch_to.alert.dismiss()

    def get_attribute(self, locator, attribute):
        """获取元素的属性值"""
        logger.info(f'获取元素的属性值：{self._find_element(locator).get_attribute(attribute)}')
        return self._find_element(locator).get_attribute(attribute)

    def into_frame(self, locator):
        """进入frame"""
        if self.is_visible(locator):
            self.driver.switch_to.frame(self._find_element(locator))
            logger.info(f'进入frame：{locator}')
        else:
            logger.error(f'元素不可见：{locator}')

    def out_frame(self):
        """退出frame"""
        self.driver.switch_to.default_content()
        logger.info('退出frame')

    def switch_to_window(self, window_name):
        """切换到指定窗口"""
        all_handles = self.driver.window_handles
        for handle in all_handles:
            self.driver.switch_to.window(handle)
            if self.driver.title == window_name:
                logger.info(f'切换到指定窗口：{window_name}')
                break

    def execute_js(self, script):
        self.driver.execute_script(script)
        logger.info(f'执行JS：{script}')

    def scroll_element(self, locator):
        """
        拖动滚动条至目标元素
        :param locator: 定位方法+定位表达式组合字符串
        """
        script = "return arguments[0].scrollIntoView();"
        element = self._find_element(locator)
        self.driver.execute_script(script, element)
        logger.info(f'滚动至元素：{locator}')

    def scroll_top(self):
        """
        滚动至顶部
        """
        self.execute_js("window.scrollTo(document.body.scrollHeight,0)")
        logger.info('滚动至顶部')

    def scroll_bottom(self):
        """滚动至底部"""
        self.execute_js("window.scrollTo(0,document.body.scrollHeight)")
        logger.info('滚动至底部')

    def back(self):
        """返回上一页"""
        self.driver.back()
        logger.info('返回上一页')

    def forward(self):
        """前进到下一页"""
        self.driver.forward()
        logger.info('前进到下一页')

    def refresh(self):
        """刷新页面"""
        self.driver.refresh()
        logger.info('刷新页面')

    def screenshot(self, file_path=SCREENSHOT_DIR, info='_'):
        """
        截图,起名为：文件名-方法名-注释`
        :param file_path: 保存路径
        :param info: 截图说明
        """

        try:

            classname = self.__class__.__name__
            # 获取方法名称
            test_case_name = inspect.stack()[1][3]
            test_case_name = test_case_name.replace('<', '').replace('>', '')
            print(test_case_name)
            # 确保文件路径存在，如果不存在，则创建
            if not os.path.exists(file_path):
                os.makedirs(file_path)
            # 设置保存名称格式
            file_name = f"{classname}@{test_case_name}{time.strftime('%Y-%m-%d_%H-%M-%S')}.png"
            filepath =os.path.join(file_path, file_name)
            # 截图
            self.driver.save_screenshot(filepath)
            logger.info(f'截图保存路径：{filepath}')
        except OSError as e:
            logger.error(f"文件路径创建失败：{e}")
        except Exception as e:
            logger.error(f"保存截图时发生错误：{e}")


if __name__ == '__main__':

    # 元素定位locator
    input_box_locator = ('name', 'wd')
    input_box_value = 'CSDN'

    # 初始化浏览器
    driver = BasePage()
    try:
        # 打开一个网站
        driver.get('https://www.baidu.com')
        driver.input_text(input_box_locator, input_box_value)
        print(input_box_locator)
        time.sleep(3)
        # 找到搜索框，输入 'CSDN' 后回车搜索
        driver.enter(input_box_locator)
        time.sleep(2)
        driver.screenshot()
        # 设置强制等待时间
        time.sleep(2)
        print('结束')

    except NoSuchElementException as e:
        print(f"error元素未找到哦:{e}")
    except Exception as e:
        print(f"error:{e}", str(e))
    finally:
        # 完成后关闭浏览器
        driver.quit()
