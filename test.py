import json
from io import BytesIO
from time import sleep

import cv2
import numpy as np
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from PIL import Image
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

from common.paths import CHROMEDRIVER_DIR


class DragCaptchaSolver:
    """
    DragCaptchaSolver类用于自动解决拖拽验证码。
    使用Selenium WebDriver与网页交互，捕获验证码图像，处理图像确定滑块位置，
    并自动执行拖拽操作来解决验证码。
    """

    def __init__(self, driver_path):
        """
        初始化WebDriver。

        参数:
        driver_path (str): Chrome WebDriver的文件路径。
        """
        self.driver = webdriver.Chrome(service=Service(driver_path))

    def open_website(self, url):
        """
        打开指定的网页。

        参数:
        url (str): 网页URL。
        """
        self.driver.get(url)

    def capture_captcha_images(self, background_locator, background_value, slider_locator, slider_value):
        """
        截取背景图片和滑块图片。

        参数:
        background_xpath (str): 背景图片的XPath。
        slider_xpath (str): 滑块图片的XPath。

        返回:
        tuple: 包含背景图片和滑块图片的元组。
        """
        # 截取背景图片和滑块图片
        background_element = self.driver.find_element(background_locator,background_value)
        slider_element = self.driver.find_element(slider_locator,slider_value)

        background_location = background_element.location
        background_size = background_element.size
        slider_location = slider_element.location
        slider_size = slider_element.size

        screenshot = self.driver.get_screenshot_as_png()
        screenshot = Image.open(BytesIO(screenshot))
        # print('背景图片', screenshot)

        background_image = screenshot.crop((
            background_location['x'],
            background_location['y'],
            background_location['x'] + background_size['width'],
            background_location['y'] + background_size['height']
        ))

        slider_image = screenshot.crop((
            slider_location['x'],
            slider_location['y'],
            slider_location['x'] + slider_size['width'],
            slider_location['y'] + slider_size['height']
        ))

        return background_image, slider_image

    def process_images(self, background_image, slider_image):
        """
        处理图像以找到滑块的中心位置。

        参数:
        background_image (PIL.Image.Image): 背景图片。
        slider_image (PIL.Image.Image): 滑块图片。

        返回:
        int: 滑块的中心位置的x坐标。
        """
        # 将图像转换为灰度图像
        background_gray = cv2.cvtColor(np.array(background_image), cv2.COLOR_RGB2GRAY)
        slider_gray = cv2.cvtColor(np.array(slider_image), cv2.COLOR_RGB2GRAY)
        print(background_gray)

        # 使用模板匹配找到滑块的位置
        result = cv2.matchTemplate(background_gray, slider_gray, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        print(cv2.minMaxLoc(result))

        # 获取滑块的中心位置
        top_left = max_loc
        bottom_right = (top_left[0] + slider_gray.shape[1], top_left[1] + slider_gray.shape[0])
        center_x = (top_left[0] + bottom_right[0]) / 2

        return center_x

    def drag_slider(self, slider_locator, slider_value, distance):
        """
        拖动滑块到指定的距离。

        参数:
        slider_xpath (str): 滑块的XPath。
        distance (int): 滑块需要移动的距离。
        """
        slider_element = self.driver.find_element(slider_locator, slider_value)
        action = ActionChains(self.driver)
        action.click_and_hold(slider_element).move_by_offset(distance, 0).release().perform()

    def solve_captcha(self, background_locator, background_value, slider_locator, slider_value):
        """
        执行解决验证码的操作。

        参数:
        background_xpath (str): 背景图片的XPath。
        slider_xpath (str): 滑块的XPath。
        """
        background_image, slider_image = self.capture_captcha_images(background_locator, background_value, slider_locator, slider_value)
        distance = self.process_images(background_image, slider_image)
        self.drag_slider( slider_locator, slider_value, distance)

    def close_browser(self):
        """
        关闭WebDriver。
        """
        self.driver.close()
        self.driver.quit()


# 示例使用
if __name__ == "__main__":
    solver = DragCaptchaSolver(CHROMEDRIVER_DIR)
    solver.open_website('http://10.200.15.3')
    sleep(2)
    solver.driver.find_element(By.ID,'loginId').send_keys('admin_01')
    solver.driver.find_element(By.ID,'password').send_keys('Mugroup123*')
    sleep(1)
    solver.driver.find_element(By.CLASS_NAME,"ant-btn").click()
    print('已定位验证图片')
    sleep(2)
    solver.solve_captcha(By.CLASS_NAME,'verify-img-panel', By.CLASS_NAME,'verify-sub-block')
    sleep(3)
    solver.close_browser()

    # data = {"name": "Alice","age": 30,"is_student": False}
    # python_data = json.dumps(data)
    # json_data = json.loads(python_data)
    # print(python_data)
    # print(type(python_data))
    # print(python_data[0])
    #
    # print(json_data)
    # print(type(json_data))
    # print(json_data['name'])


