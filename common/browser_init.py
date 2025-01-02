import time

from selenium import webdriver
from selenium.common import WebDriverException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait

from config.config import CHROME_CONFIG
from common.paths import *
from tools.logs import logger


class BrowserInit(object):
    """
    初始化浏览器配置项
    """
    def __init__(self, browser='Chrome'):
        """
        :param browser:
        """

        self.headless = CHROME_CONFIG['headless']
        self.sandbox = CHROME_CONFIG['sandbox']
        self.shm = CHROME_CONFIG['shm']
        self.detach = CHROME_CONFIG['detach']
        self.enable_automation = CHROME_CONFIG['enable_automation']
        self.driver = self._init_browser(browser)

    def _init_browser(self, browser):
        """
        :param browser: 浏览器类型
        :return:
        """
        # # 自动下载并管理 ChromeDriver
        # service = Service(ChromeDriverManager().install())
        # self.driver = webdriver.Chrome(service=service)

        # # 添加 Chrome 和 ChromeDriver 路径到环境变量
        # os.environ["PATH"] += os.pathsep + CHROMEBROWSER_DIR
        # os.environ["PATH"] += os.pathsep + CHROMEDRIVER_DIR

        # 指定驱动路径
        if browser == 'Chrome':
            driver = self._init_chrome()
            # 指定等待秒数（必须，否则后续继承该类的模块会报错）
            self.wait = WebDriverWait(driver, 10, 0.5)
            driver.maximize_window()
            logger.info('初始化浏览器完成')
            return  driver
        elif browser == 'Firefox':
            # TODO: 实现Firefox浏览器的初始化
            logger.info('Firefox浏览器目前尚未实现')
        elif browser == 'Edge' or browser == 'IE':
            # TODO: 实现Edge或IE浏览器的初始化
            logger.info('Edge或IE浏览器目前尚未实现')
        else:
            logger.error('不支持的浏览器')
            raise Exception('不支持的浏览器')

    def _init_chrome(self, chrome_browser_dir=CHROMEBROWSER_DIR, chrome_driver_dir=CHROMEDRIVER_DIR):
        """
        初始化浏览器,指定chrome浏览器、驱动路径
        :param chrome_browser_dir:
        :param chrome_driver_dir:
        :return:
        """
        if not chrome_browser_dir or not chrome_driver_dir:
            logger.error('Chrome浏览器或驱动路径未设置')
            raise Exception('Chrome浏览器或驱动路径未设置')

        options = Options()
        # 设置Chrome浏览器二进制文件位置
        options.binary_location = chrome_browser_dir
        # 配置Chrome浏览器选项
        self._configure_chrome_options(options)

        # 初始化Chrome驱动服务
        service = Service(executable_path = chrome_driver_dir,port=3333)

        # 使用配置初始化WebDriver实例
        max_retries = 3
        for attempt in range(max_retries):
            try:
                # 初始化浏览器，传入指定配置项
                logger.info('初始化浏览器')
                driver = webdriver.Chrome(service=service, options=options)
                # 检查浏览器是否已启动
                logger.info('浏览器已启动')
                if driver.session_id:
                    print("WebDriver会话有效。")
                    # 执行操作
                else:
                    print("WebDriver会话无效，正在尝试重新启动...")
                    driver.quit()  # 关闭无效会话
                    driver = webdriver.Chrome(service=service, options=options)  # 重新启动浏览器
                logger.info('已启动浏览器')
                return driver

            except WebDriverException as e:
                print("WebDriver会话无效，正在尝试重新启动...")
                logger.error(f"尝试 {attempt + 1} 次启动浏览器失败: {e}")
                if attempt == max_retries - 1:
                    raise

    def _configure_chrome_options(self, options):
        """
        配置Chrome浏览器选项
        :param options:
        :return:
        """
        if self.headless == 'true':
            logger.info('启用无头模式')
            return options.add_argument('--headless')
        if self.sandbox == 'true':
            logger.info('启用沙箱模式')
            options.add_argument('--no-sandbox')
        if self.shm == 'true':
            logger.info('启用共享内存')
            options.add_argument('--disable-dev-shm-usage')
        if self.detach == 'true':
            logger.info('分离进程')
            options.add_experimental_option('detach', True)
        if self.enable_automation == 'true':
            logger.info('排除自动化标志')
            # 排除开关选项中的 “enable-automation”，以防止被检测为自动化测试任务
            options.add_experimental_option('excludeSwitches', ['enable-automation'])
            # 避开网站自动化工具检测
            options.add_argument("--disable-blink-features=AutomationControlled")


if __name__ == '__main__':
    # 初始化浏览器
    chrome = BrowserInit()
    driver = chrome.driver
    driver.get("https://www.baidu.com")
    # print(driver.window_handles)
    # 元素定位
    input_locator=driver.find_element('id','kw')
    btn_locator=driver.find_element('id','su')
    # 元素操作
    input_locator.send_keys('特朗普')
    time.sleep(0.5)
    btn_locator.click()
    time.sleep(2)

    # # 打开新窗口
    # driver.get('http://10.200.15.3')
    # print(driver.window_handles)
    # time.sleep(3)
    start = time.time()
    driver.close()
    # time.sleep(3)
    # 关闭浏览器、退出驱动、释放资源
    driver.quit()
    end = time.time()
    print(f'关闭浏览器时间：{end - start}')
    print('开始回收资源')

