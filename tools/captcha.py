import os
import random
import cv2
import numpy as np
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from PIL import Image
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

from common.paths import CHROMEDRIVER_DIR, CAPTCHA_DIR


class ShapeMatchCaptchaSolver:
    """
    基于轮廓形状匹配的滑块验证码破解
    适用：滑块拼图验证码（通过计算形状特征匹配缺口位置）
    用法：
        solver = ShapeMatchCaptchaSolver(driver)
        distance = solver.solve_captcha('背景图class', '滑块图class')
    """
    def __init__(self, driver):
        self.driver = driver
        self.background_image_path = os.path.join(CAPTCHA_DIR, 'background.png')
        self.slider_image_path = os.path.join(CAPTCHA_DIR, 'slider.png')

    def get_captcha_images(self, background_element, slider_element):
        time.sleep(1)
        background_element.screenshot(self.background_image_path)
        time.sleep(1)
        slider_element.screenshot(self.slider_image_path)

    def preprocess_image(self, image_path):
        img = cv2.imread(image_path, 0)
        _, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
        return binary

    def find_contours(self, binary_image):
        contours, _ = cv2.findContours(binary_image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        return contours

    def get_shape_features(self, contour):
        area = cv2.contourArea(contour)
        perimeter = cv2.arcLength(contour, True)
        if perimeter > 0:
            circularity = 4 * np.pi * area / (perimeter ** 2)
        else:
            circularity = 0
        return area, perimeter, circularity

    def match_shape(self, slider_contour, background_contours):
        best_match = None
        best_score = float('inf')
        best_position = (0, 0)

        slider_area, slider_perimeter, slider_circularity = self.get_shape_features(slider_contour)

        for contour in background_contours:
            area, perimeter, circularity = self.get_shape_features(contour)

            area_diff = abs(area - slider_area)
            perimeter_diff = abs(perimeter - slider_perimeter)
            circularity_diff = abs(circularity - slider_circularity)

            score = area_diff * 0.4 + perimeter_diff * 0.4 + circularity_diff * 0.2

            if score < best_score:
                best_score = score
                best_match = contour
                M = cv2.moments(contour)
                if M['m00'] > 0:
                    cx = int(M['m10'] / M['m00'])
                    cy = int(M['m01'] / M['m00'])
                    best_position = (cx, cy)

        return best_position

    def calculate_distance(self):
        background_binary = self.preprocess_image(self.background_image_path)
        slider_binary = self.preprocess_image(self.slider_image_path)

        background_contours = self.find_contours(background_binary)
        slider_contours = self.find_contours(slider_binary)

        if not slider_contours:
            return 0

        slider_contour = max(slider_contours, key=cv2.contourArea)
        target_x, _ = self.match_shape(slider_contour, background_contours)

        slider_x = 0
        distance = target_x - slider_x

        return distance

    def simulate_drag(self, slider_element, distance):
        action = ActionChains(self.driver)
        action.click_and_hold(slider_element).perform()
        time.sleep(0.5)

        steps = 5
        step_distance = distance / steps
        for i in range(steps):
            action.move_by_offset(xoffset=step_distance, yoffset=0).perform()
            time.sleep(0.1)

        time.sleep(0.5)
        action.release().perform()

    def solve_captcha(self, background_selector, slider_selector):
        """
        执行验证码破解流程
        参数:
            background_selector: 背景图的CSS class名称
            slider_selector: 滑块图的CSS class名称
        返回:
            distance: 计算出的滑动距离（像素）
        用法:
            solver = ShapeMatchCaptchaSolver(driver)
            distance = solver.solve_captcha('verify-img-panel', 'verify-sub-block')
        """
        background_element = self.driver.find_element(By.CLASS_NAME, background_selector)
        slider_element = self.driver.find_element(By.CLASS_NAME, slider_selector)

        self.get_captcha_images(background_element, slider_element)
        distance = self.calculate_distance()
        self.simulate_drag(slider_element, distance)

        return distance


class DragCaptchaSolver:
    """
    基于像素对比的滑块验证码破解
    适用：简单的滑块验证码（通过逐像素对比定位缺口）
    用法：
        solver = DragCaptchaSolver(driver_path)
        solver.solve_captcha('背景图class', '滑块图class')
    """
    def __init__(self, driver_path):
        self.driver = webdriver.Chrome(service=Service(driver_path))
        self.background_image_path = os.path.join(CAPTCHA_DIR, 'background.png')
        self.slider_image_path = os.path.join(CAPTCHA_DIR, 'slider.png')

    def open_website(self, url):
        self.driver.get(url)

    def close_browser(self):
        self.driver.quit()

    def get_captcha_images(self, background_element, slider_element):
        time.sleep(1)
        background_element.screenshot(self.background_image_path)
        time.sleep(1)
        slider_element.screenshot(self.slider_image_path)

    def calculate_distance(self):
        background = Image.open(self.background_image_path)
        slider = Image.open(self.slider_image_path)

        left = 0
        for i in range(background.width):
            if background.getpixel((i, background.height // 2)) != slider.getpixel((0, slider.height // 2)):
                left = i
                break
        return left

    def simulate_drag(self, slider_element, distance):
        action = ActionChains(self.driver)
        action.click_and_hold(slider_element).perform()
        time.sleep(0.5)
        action.move_by_offset(xoffset=distance, yoffset=0).perform()
        time.sleep(0.5)
        action.release().perform()

    def solve_captcha(self, background_selector, slider_selector):
        """
        执行验证码破解流程
        参数:
            background_selector: 背景图的CSS class名称
            slider_selector: 滑块图的CSS class名称
        用法:
            solver = DragCaptchaSolver(driver_path)
            solver.solve_captcha('verify-img-panel', 'verify-sub-block')
        """
        background_element = self.driver.find_element(By.CLASS_NAME, background_selector)
        slider_element = self.driver.find_element(By.CLASS_NAME, slider_selector)

        self.get_captcha_images(background_element, slider_element)
        distance = self.calculate_distance()
        self.simulate_drag(slider_element, distance)
        self.driver.quit()


class TemplateMatchCaptchaSolver:
    """
    基于OpenCV模板匹配的滑块验证码破解
    适用：滑块拼图验证码（极验/网易盾等），带拟人化拖动轨迹
    用法：
        solver = TemplateMatchCaptchaSolver(driver)
        distance = solver.solve_captcha('背景图class', '滑块图class')
    """
    def __init__(self, driver):
        self.driver = driver
        self.background_image_path = os.path.join(CAPTCHA_DIR, 'background.png')
        self.slider_image_path = os.path.join(CAPTCHA_DIR, 'slider.png')

    def get_captcha_images(self, background_element, slider_element):
        time.sleep(1)
        background_element.screenshot(self.background_image_path)
        time.sleep(1)
        slider_element.screenshot(self.slider_image_path)

    def calculate_distance_by_template(self):
        bg = cv2.imread(self.background_image_path, 0)
        slider = cv2.imread(self.slider_image_path, 0)

        result = cv2.matchTemplate(bg, slider, cv2.TM_CCOEFF_NORMED)
        _, _, _, max_loc = cv2.minMaxLoc(result)

        return max_loc[0]

    def human_like_drag(self, slider_element, distance):
        action = ActionChains(self.driver)
        action.click_and_hold(slider_element).perform()
        time.sleep(random.uniform(0.2, 0.4))

        remaining = distance
        while remaining > 0:
            step = random.randint(5, 15) if remaining > 20 else remaining
            y_offset = random.randint(-2, 2)
            action.move_by_offset(step, y_offset).perform()
            remaining -= step
            time.sleep(random.uniform(0.01, 0.03))

        time.sleep(random.uniform(0.3, 0.6))
        action.release().perform()

    def solve_captcha(self, background_selector, slider_selector):
        """
        执行验证码破解流程
        参数:
            background_selector: 背景图的CSS class名称
            slider_selector: 滑块图的CSS class名称
        返回:
            distance: 匹配出的滑动距离（像素）
        用法:
            solver = TemplateMatchCaptchaSolver(driver)
            distance = solver.solve_captcha('verify-img-panel', 'verify-sub-block')
        """
        background_element = self.driver.find_element(By.CLASS_NAME, background_selector)
        slider_element = self.driver.find_element(By.CLASS_NAME, slider_selector)

        self.get_captcha_images(background_element, slider_element)
        distance = self.calculate_distance_by_template()
        self.human_like_drag(slider_element, distance)

        return distance


class JsBypassCaptchaSolver:
    """
    基于JS注入的验证码绕过
    适用：内部测试系统，直接通过JS隐藏验证码并触发成功回调
    用法：
        solver = JsBypassCaptchaSolver(driver)
        solver.solve_captcha('.captcha-container')
    """
    def __init__(self, driver):
        self.driver = driver

    def hide_captcha_container(self, container_selector='.captcha-container'):
        self.driver.execute_script(f"""
            var el = document.querySelector('{container_selector}');
            if (el) el.style.display = 'none';
        """)

    def set_captcha_passed_flag(self):
        self.driver.execute_script("""
            window.captchaPassed = true;
        """)

    def trigger_success_callback(self):
        self.driver.execute_script("""
            if (typeof verifyCallback === 'function') {
                verifyCallback({ status: 'success' });
            }
            if (typeof captchaSuccess === 'function') {
                captchaSuccess();
            }
            if (typeof onSuccess === 'function') {
                onSuccess();
            }
        """)

    def remove_captcha_overlay(self):
        self.driver.execute_script("""
            var overlays = document.querySelectorAll('.captcha-overlay, .geetest_popup, .nc-container');
            overlays.forEach(function(el) {
                el.style.display = 'none';
            });
        """)

    def disable_event_listeners(self):
        self.driver.execute_script("""
            var container = document.querySelector('.captcha-container');
            if (container) {
                container.style.pointerEvents = 'none';
            }
        """)

    def solve_captcha(self, container_selector='.captcha-container'):
        """
        执行JS注入绕过验证码
        参数:
            container_selector: 验证码容器的CSS选择器（默认 '.captcha-container'）
        返回:
            True 表示绕过完成
        用法:
            solver = JsBypassCaptchaSolver(driver)
            solver.solve_captcha('.captcha-container')
        """
        self.hide_captcha_container(container_selector)
        time.sleep(0.5)
        self.set_captcha_passed_flag()
        self.trigger_success_callback()
        self.remove_captcha_overlay()

        return True


class CookieDisableCaptchaSolver:
    """
    基于Cookie/Storage注入的验证码绕过
    适用：通过注入localStorage、sessionStorage和Cookie标记绕过验证码
    用法：
        solver = CookieDisableCaptchaSolver(driver)
        solver.solve_captcha()
    """
    def __init__(self, driver):
        self.driver = driver

    def set_captcha_disabled_cookie(self, cookie_name='captcha_disabled', cookie_value='true'):
        self.driver.add_cookie({
            'name': cookie_name,
            'value': cookie_value,
            'path': '/'
        })

    def set_verified_cookie(self):
        self.driver.add_cookie({
            'name': 'captcha_verified',
            'value': 'true',
            'path': '/'
        })

    def inject_verified_local_storage(self):
        self.driver.execute_script("""
            localStorage.setItem('captcha_verified', 'true');
            sessionStorage.setItem('captcha_passed', 'true');
        """)

    def remove_captcha_params_from_url(self):
        current_url = self.driver.current_url
        if 'captcha' in current_url or 'verify' in current_url:
            self.driver.get(current_url.split('?')[0])

    def solve_captcha(self):
        """
        执行Cookie/Storage注入绕过验证码
        用法:
            solver = CookieDisableCaptchaSolver(driver)
            solver.solve_captcha()
        """
        self.inject_verified_local_storage()
        self.set_captcha_disabled_cookie()
        self.set_verified_cookie()
        self.driver.refresh()
        time.sleep(1)
        self.remove_captcha_params_from_url()

        return True


class EdgeDetectCaptchaSolver:
    """
    基于Canny边缘检测的滑块验证码破解
    适用：缺口边界清晰的滑块验证码（通过边缘检测定位缺口）
    用法：
        solver = EdgeDetectCaptchaSolver(driver)
        distance = solver.solve_captcha('背景图class', '滑块图class')
    """
    def __init__(self, driver):
        self.driver = driver
        self.background_image_path = os.path.join(CAPTCHA_DIR, 'background.png')
        self.slider_image_path = os.path.join(CAPTCHA_DIR, 'slider.png')

    def get_captcha_images(self, background_element, slider_element):
        time.sleep(1)
        background_element.screenshot(self.background_image_path)
        time.sleep(1)
        slider_element.screenshot(self.slider_image_path)

    def calculate_distance_by_edge(self):
        img = cv2.imread(self.background_image_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        edges = cv2.Canny(gray, 100, 200)
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        for contour in contours:
            x, y, w, h = cv2.boundingRect(contour)
            if 30 < w < 80 and 30 < h < 80:
                return x

        return 0

    def simulate_drag(self, slider_element, distance):
        action = ActionChains(self.driver)
        action.click_and_hold(slider_element).perform()
        time.sleep(0.3)

        remaining = distance
        while remaining > 0:
            step = random.randint(5, 20) if remaining > 25 else remaining
            y_offset = random.randint(-3, 3)
            action.move_by_offset(step, y_offset).perform()
            remaining -= step
            time.sleep(random.uniform(0.01, 0.04))

        time.sleep(0.4)
        action.release().perform()

    def solve_captcha(self, background_selector, slider_selector):
        """
        执行验证码破解流程
        参数:
            background_selector: 背景图的CSS class名称
            slider_selector: 滑块图的CSS class名称
        返回:
            distance: 边缘检测计算出的滑动距离（像素）
        用法:
            solver = EdgeDetectCaptchaSolver(driver)
            distance = solver.solve_captcha('verify-img-panel', 'verify-sub-block')
        """
        background_element = self.driver.find_element(By.CLASS_NAME, background_selector)
        slider_element = self.driver.find_element(By.CLASS_NAME, slider_selector)

        self.get_captcha_images(background_element, slider_element)
        distance = self.calculate_distance_by_edge()
        self.simulate_drag(slider_element, distance)

        return distance


class ParameterInjectCaptchaSolver:
    """
    基于参数注入的验证码绕过
    适用：反爬检测严格的环境（隐藏webdriver标记 + 重写验证函数 + 伪装浏览器属性）
    用法：
        solver = ParameterInjectCaptchaSolver(driver)
        solver.solve_captcha()
    """
    def __init__(self, driver):
        self.driver = driver

    def hide_webdriver_flag(self):
        self.driver.execute_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)

    def dispatch_captcha_passed_event(self):
        self.driver.execute_script("""
            var event = new CustomEvent('captcha-passed', {
                detail: { pass: true, status: 'success' }
            });
            window.dispatchEvent(event);
        """)

    def override_captcha_function(self):
        self.driver.execute_script("""
            if (window._captcha) {
                window._captcha.verify = function() {
                    return Promise.resolve({ success: true });
                };
            }
            if (window.geetest) {
                window.geetest.prototype.validate = function() {
                    return { success: true };
                };
            }
        """)

    def set_navigator_properties(self):
        self.driver.execute_script("""
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3, 4, 5]
            });
            Object.defineProperty(navigator, 'languages', {
                get: () => ['zh-CN', 'zh', 'en']
            });
        """)

    def solve_captcha(self):
        """
        执行参数注入绕过验证码
        用法:
            solver = ParameterInjectCaptchaSolver(driver)
            solver.solve_captcha()
        """
        self.hide_webdriver_flag()
        self.set_navigator_properties()
        self.override_captcha_function()
        self.dispatch_captcha_passed_event()

        self.driver.execute_script("""
            document.querySelectorAll('.captcha-container, .geetest_popup, .nc-container')
                .forEach(function(el) { el.style.display = 'none'; });
        """)

        return True



if __name__ == "__main__":
    # ===================================================================
    # ShapeMatchCaptchaSolver 使用示例
    # 适用：滑块拼图验证码（轮廓匹配法）
    # 用法：
    #   solver = ShapeMatchCaptchaSolver(driver)
    #   distance = solver.solve_captcha('背景图class', '滑块图class')
    # ===================================================================
    driver = webdriver.Chrome(service=Service(CHROMEDRIVER_DIR))
    solver = ShapeMatchCaptchaSolver(driver)

    solver.driver.get('http://10.200.15.3')
    time.sleep(1)
    solver.driver.find_element(By.ID, 'loginId').send_keys('admin_01')
    solver.driver.find_element(By.ID, 'password').send_keys('Mugroup123*')
    time.sleep(1)
    solver.driver.find_element(By.CLASS_NAME, "ant-btn").click()
    time.sleep(2)

    try:
        distance = solver.solve_captcha('verify-img-panel', 'verify-sub-block')
        print(f'验证码已破解，滑动距离: {distance}')
        time.sleep(3)
    finally:
        solver.driver.quit()
