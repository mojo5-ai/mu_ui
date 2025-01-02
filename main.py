import os
import pytest
from common.paths import REPORT_DIR
from config.config import WECOM_CONFIG
from tools.send_message import WeComSender


"""
收集用例，运行用例，生成报告
"""

def run_case():
    # 运行程序、生成报告、发送邮件
    pytest.main(['-s','-v','--alluredir', 'reports/allure-report'])
    os.system(r'allure generate reports/allure-reports -o reports/html --clean')
    os.system(r'allure serve reports/allure-report')
    os.system(r'allure open reports/html')

    # 发送邮件
    wecom_sender = WeComSender(WECOM_CONFIG.get('corpid'), WECOM_CONFIG.get('corpsecret'), WECOM_CONFIG.get('agentid'))
    media_id = wecom_sender.upload_media("file", os.path.join(REPORT_DIR,"reports/html"))
    response = wecom_sender.send_message_with_attachment(media_id=media_id)
    print(response)


if __name__ == '__main__':
    run_case()
