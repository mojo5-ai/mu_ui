import os
from tools.read_data import ReaderData
from common.paths import CONFIG_DIR, LOGIN_DATA, LOG_DIR, HR_DATA

"""
配置文件
"""
config_data = ReaderData(ini_path=CONFIG_DIR).ini_data
CHROME_CONFIG = config_data.get('CHROME_CONFIG')
MYSQL_CONFIG = config_data.get('MYSQL_CONFIG')
URL_CONFIG = config_data.get('URL_CONFIG')
WECOM_CONFIG = config_data.get('WECOM_CONFIG')
# LOG_CONFIG = config_data.get('LOG_CONFIG')

"""
测试数据yaml
"""
login_data = ReaderData(yaml_path=LOGIN_DATA).yaml_data
login_success_data = login_data.get('login_success_data')
login_false_data = login_data.get('login_false_data')

hr_search_data = ReaderData(yaml_path=HR_DATA).yaml_data
hr_search_success_data = hr_search_data.get('hr_search_success_data')
hr_search_false_data = hr_search_data.get('hr_search_false_data')


"""
日志配置
"""
LOG_CONFIG = {
    'name': 'logs',
    'filename': os.path.join(LOG_DIR, 'logs.log'),
    'mode': 'a',
    'encoding': 'utf-8',
    'fmt': None,
    'debug': True
}
