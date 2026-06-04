from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from tools.captcha import ShapeMatchCaptchaSolver
import time


def test_shape_match_captcha_solver():
    """测试形状匹配验证码求解器"""
    # 初始化浏览器，使用 webdriver-manager 自动管理 ChromeDriver 版本
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    
    try:
        # 打开测试网页
        driver.get('http://10.200.15.3')
        time.sleep(1)
        
        # 输入用户名和密码
        driver.find_element('id', 'loginId').send_keys('admin_01')
        driver.find_element('id', 'password').send_keys('Mugroup123*')
        time.sleep(1)
        
        # 点击登录按钮
        driver.find_element('class name', "ant-btn").click()
        time.sleep(2)
        
        # 初始化验证码求解器
        solver = ShapeMatchCaptchaSolver(driver)
        
        # 尝试解决验证码
        try:
            distance = solver.solve_captcha('verify-img-panel', 'verify-sub-block')
            print(f'验证码已破解，滑动距离: {distance}')
            time.sleep(3)
            
            # 检查是否登录成功
            if 'dashboard' in driver.current_url.lower():
                print('登录成功！')
            else:
                print('登录失败，可能需要重新尝试验证码')
                
        except Exception as e:
            print(f'验证码破解失败: {e}')
            
    finally:
        # 关闭浏览器
        driver.quit()


if __name__ == "__main__":
    test_shape_match_captcha_solver()
