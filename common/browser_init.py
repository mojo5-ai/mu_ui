"""
浏览器初始化模块

提供浏览器驱动的初始化和管理功能，支持 Chrome、Firefox、Edge 等浏览器。
使用配置中心的配置来设置浏览器启动选项。

主要功能：
    - Chrome 浏览器初始化（支持无头模式、沙盒等配置）
    - 自动配置浏览器启动选项
    - WebDriver 会话管理和重试机制
    - 浏览器路径和驱动路径自动配置

使用示例：
    # 使用默认配置初始化浏览器
    browser = BrowserInit()
    driver = browser.driver

    # 指定端口初始化
    browser = BrowserInit(service_port=9515)

    # 使用 Firefox（暂未实现）
    browser = BrowserInit(browser='Firefox')
"""

import time
from typing import Optional, Dict

from selenium import webdriver
from selenium.common import WebDriverException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait

from config.config import get_chrome_config
from common.paths import CHROMEBROWSER_DIR, CHROMEDRIVER_DIR
from tools.logs import logger


class BrowserInit:
    """
    浏览器初始化类

    负责创建和管理 Selenium WebDriver 实例。
    通过配置文件设置浏览器启动选项，支持多种配置组合。

    类属性：
        DEFAULT_SERVICE_PORT: ChromeDriver 服务默认端口号

    实例属性：
        headless: 是否启用无头模式
        sandbox: 是否启用沙盒模式
        shm: 是否启用共享内存优化
        detach: 是否分离浏览器进程
        enable_automation: 是否排除自动化标志
        service_port: ChromeDriver 服务端口
        driver: WebDriver 实例
        wait: WebDriverWait 显式等待实例
    """

    # ChromeDriver 服务默认端口号
    DEFAULT_SERVICE_PORT: int = 9515

    def __init__(self, browser: str = 'Chrome', service_port: Optional[int] = None):
        """
        初始化浏览器

        参数：
            browser: 浏览器类型，默认为 'Chrome'
            service_port: ChromeDriver 服务端口，默认为 None（使用 DEFAULT_SERVICE_PORT）
        """
        # 从配置中心获取 Chrome 配置
        chrome_config = get_chrome_config()
        self.headless: str = chrome_config.get('headless', 'false')
        self.sandbox: str = chrome_config.get('sandbox', 'false')
        self.shm: str = chrome_config.get('shm', 'false')
        self.detach: str = chrome_config.get('detach', 'false')
        self.enable_automation: str = chrome_config.get('enable_automation', 'false')
        # 使用传入的端口或默认值
        self.service_port: int = service_port or self.DEFAULT_SERVICE_PORT
        # 初始化浏览器驱动
        self.driver = self._init_browser(browser)

    def _init_browser(self, browser: str):
        """
        根据浏览器类型初始化对应的浏览器驱动

        参数：
            browser: 浏览器类型字符串

        返回：
            初始化的 WebDriver 实例

        异常：
            Exception: 当浏览器类型不支持时抛出
        """
        if browser == 'Chrome':
            driver = self._init_chrome()
            # 设置显式等待：最多等待 10 秒，轮询间隔 0.5 秒
            self.wait = WebDriverWait(driver, 10, 0.5)
            driver.maximize_window()
            logger.info('Chrome 浏览器初始化完成')
            return driver
        elif browser == 'Firefox':
            logger.info('Firefox 浏览器目前尚未实现')
        elif browser == 'Edge' or browser == 'IE':
            logger.info('Edge 或 IE 浏览器目前尚未实现')
        else:
            logger.error(f'不支持的浏览器: {browser}')
            raise Exception(f'不支持的浏览器: {browser}')

    def _init_chrome(self,
                     chrome_browser_dir: str = CHROMEBROWSER_DIR,
                     chrome_driver_dir: str = CHROMEDRIVER_DIR) -> webdriver.Chrome:
        """
        初始化 Chrome 浏览器驱动

        参数：
            chrome_browser_dir: Chrome 浏览器可执行文件路径
            chrome_driver_dir: ChromeDriver 驱动文件路径

        返回：
            初始化的 Chrome WebDriver 实例

        异常：
            Exception: 当浏览器或驱动路径未设置，或初始化失败时抛出
        """
        # 验证路径配置
        if not chrome_browser_dir or not chrome_driver_dir:
            logger.error('Chrome 浏览器或驱动路径未设置')
            raise Exception('Chrome 浏览器或驱动路径未设置')

        # 配置 Chrome 启动选项
        options = Options()
        options.binary_location = chrome_browser_dir
        self._configure_chrome_options(options)

        # 配置 ChromeDriver 服务
        service = Service(executable_path=chrome_driver_dir, port=self.service_port)

        # 重试机制：最多尝试 3 次启动
        max_retries = 3
        for attempt in range(max_retries):
            try:
                logger.info(f'尝试启动 Chrome 浏览器 (第 {attempt + 1} 次)')
                driver = webdriver.Chrome(service=service, options=options)

                # 验证 WebDriver 会话是否有效
                if driver.session_id:
                    print("WebDriver 会话有效")
                else:
                    print("WebDriver 会话无效，正在尝试重新启动...")
                    driver.quit()
                    driver = webdriver.Chrome(service=service, options=options)

                logger.info('Chrome 浏览器已成功启动')
                return driver

            except WebDriverException as e:
                print(f"WebDriver 会话无效，正在尝试重新启动...")
                logger.error(f"第 {attempt + 1} 次启动浏览器失败: {e}")
                if attempt == max_retries - 1:
                    # 达到最大重试次数，抛出异常
                    raise

        raise Exception("无法初始化 Chrome 浏览器")

    def _configure_chrome_options(self, options: Options) -> None:
        """
        配置 Chrome 浏览器启动选项

        根据实例属性中的配置，设置对应的 Chrome 启动参数。

        参数：
            options: Chrome Options 实例
        """
        # 无头模式（不显示浏览器窗口）
        if self.headless == 'true':
            logger.info('启用无头模式')
            options.add_argument('--headless')

        # 沙盒模式（Linux 环境需要禁用）
        if self.sandbox == 'true':
            logger.info('启用沙箱模式')
            options.add_argument('--no-sandbox')

        # 共享内存优化（解决 Docker 容器中的 /dev/shm 空间不足问题）
        if self.shm == 'true':
            logger.info('启用共享内存优化')
            options.add_argument('--disable-dev-shm-usage')

        # 分离模式（浏览器进程独立于测试脚本）
        if self.detach == 'true':
            logger.info('启用分离模式')
            options.add_experimental_option('detach', True)

        # 排除自动化标志（使浏览器看起来不像被自动化控制）
        if self.enable_automation == 'true':
            logger.info('排除自动化标志')
            options.add_experimental_option('excludeSwitches', ['enable-automation'])
            options.add_argument("--disable-blink-features=AutomationControlled")


if __name__ == '__main__':
    # 测试代码：验证浏览器初始化功能
    chrome = BrowserInit()
    driver = chrome.driver

    # 打开百度首页
    driver.get("https://www.baidu.com")

    # 查找输入框和按钮
    input_locator = driver.find_element('id', 'chat-textarea')
    btn_locator = driver.find_element('id', 'chat-submit-button')

    # 输入内容并点击
    input_locator.send_keys('特朗普')
    time.sleep(0.5)
    btn_locator.click()
    time.sleep(2)

    # 关闭浏览器并计时
    start = time.time()
    driver.close()
    driver.quit()
    end = time.time()
    print(f'关闭浏览器耗时：{end - start:.2f} 秒')
    print('浏览器资源已回收')
    
