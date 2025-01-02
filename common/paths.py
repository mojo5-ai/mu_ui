import os.path

from tools.get_path import get_root_path


# 项目更目录路径
ROOT_DIR = get_root_path()
# 获取当前目录上一级
PARENT_DIR = os.path.dirname(ROOT_DIR)

# # 浏览器路径-macos
# CHROMEDRIVER_DIR = os.path.join(ROOT_DIR, "browsers/google/chromedriver_arm64/chromedriver")
# # 驱动路径-macos
# CHROMEBROWSER_DIR = os.path.join(ROOT_DIR, "browsers/google/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing")Testing

# 浏览器路径-windows
CHROMEBROWSER_DIR = os.path.join(PARENT_DIR, r'browsers\google_windows\chrome-win64\chrome.exe')
# 驱动路径-windows
CHROMEDRIVER_DIR = os.path.join(PARENT_DIR, r'browsers\google_windows\chromedriver-win64\chromedriver.exe')

# config配置路径
CONFIG_DIR = os.path.join(ROOT_DIR, r"config\config.ini")
# 图片验证保存路径
CAPTCHA_DIR = os.path.join(ROOT_DIR, r"output\captcha_images")
# 截图保存路径
SCREENSHOT_DIR = os.path.join(ROOT_DIR, r"output\screenshot_images")
# 日志保存路径
LOG_DIR = os.path.join(ROOT_DIR, r"output\logs")
# 测试报告保存路径
REPORT_DIR = os.path.join(ROOT_DIR, r"output\reports")

# 测试路径
LOGIN_DATA = os.path.join(ROOT_DIR, r"test_data\login_data.yaml")
HR_DATA = os.path.join(ROOT_DIR, r"test_data\hr_data.yaml")

if __name__ == '__main__':

    print(ROOT_DIR)
    print(CHROMEDRIVER_DIR)
    print(CHROMEBROWSER_DIR)
    print(CONFIG_DIR)
    print(type(CONFIG_DIR))
    print(PARENT_DIR)