import os

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from PIL import Image
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

from common.paths import CHROMEDRIVER_DIR, CAPTCHA_DIR


class DragCaptchaSolver:
    def __init__(self, driver_path):
        self.driver = webdriver.Chrome(service=Service(driver_path))
        self.background_image_path = os.path.join(CAPTCHA_DIR,'background.png')
        self.slider_image_path = os.path.join(CAPTCHA_DIR,'slider.png')

    def open_website(self, url):
        self.driver.get(url)

    def close_browser(self):
        # self.driver.close()
        # time.sleep(1)
        self.driver.quit()

    def get_captcha_images(self, background_element, slider_element):
        # 截取背景图片
        time.sleep(1)
        background_element.screenshot(self.background_image_path)
        # 截取滑块图片
        time.sleep(1)
        slider_element.screenshot(self.slider_image_path)

    def calculate_distance(self):
        # 加载背景图片和滑块图片
        background = Image.open(self.background_image_path)
        slider = Image.open(self.slider_image_path)

        # 计算滑块需要移动的距离
        # 像素对比
        left = 0
        for i in range(background.width):
            if background.getpixel((i, background.height // 2)) != slider.getpixel((0, slider.height // 2)):
                left = i
                break
        return left

    def simulate_drag(self, slider_element, distance):
        # 模拟滑动操作
        action = ActionChains(self.driver)
        action.click_and_hold(slider_element).perform()
        time.sleep(0.5)
        action.move_by_offset(xoffset=distance, yoffset=0).perform()
        time.sleep(0.5)
        action.release().perform()

    def solve_captcha(self, background_selector, slider_selector):
        # 打开目标网页
        # self.driver.get(url)

        # 获取背景图片和滑块图片元素
        background_element = self.driver.find_element(By.CLASS_NAME,background_selector)
        slider_element = self.driver.find_element(By.CLASS_NAME,slider_selector)

        # 获取验证码图片
        self.get_captcha_images(background_element, slider_element)

        # 计算滑动距离
        distance = self.calculate_distance()

        # 模拟滑动操作
        self.simulate_drag(slider_element, distance)

        # 关闭浏览器
        self.driver.quit()


# 示例用法
if __name__ == "__main__":
    solver = DragCaptchaSolver(CHROMEDRIVER_DIR)

    solver.open_website('http://10.200.15.3')
    time.sleep(1)
    solver.driver.find_element(By.ID,'loginId').send_keys('admin_01')
    solver.driver.find_element(By.ID,'password').send_keys('Mugroup123*')
    time.sleep(1)
    solver.driver.find_element(By.CLASS_NAME,"ant-btn").click()
    time.sleep(2)

    solver.solve_captcha('verify-img-panel', 'verify-sub-block')
    print('验证码已破解')
    time.sleep(3)
    solver.close_browser()

