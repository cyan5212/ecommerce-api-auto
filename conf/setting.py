import logging
import os
import sys

DIR_BASE = os.path.dirname(os.path.dirname(__file__))
if DIR_BASE not in sys.path:
    sys.path.append(DIR_BASE)

# 日志输出级别
LOG_LEVEL = logging.DEBUG         # 写入文件
STREAM_LOG_LEVEL = logging.DEBUG  # 输出控制台

# 接口超时时间（秒）
API_TIMEOUT = 60

# 生成测试报告类型：allure 或 tm
REPORT_TYPE = 'allure'

# 是否开启钉钉群战报推送
dd_msg = False

# 项目核心文件路径
FILE_PATH = {
    'CONFIG': os.path.join(DIR_BASE, 'conf', 'config.ini'),
    'LOG': os.path.join(DIR_BASE, 'logs'),
    'YAML': DIR_BASE,
    'TEMP': os.path.join(DIR_BASE, 'report', 'temp'),
    'TMR': os.path.join(DIR_BASE, 'report', 'tmreport'),
    'EXTRACT': os.path.join(DIR_BASE, 'extract.yaml'),
}

# 默认请求头信息
LOGIN_HEADER = {
    'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Connection': 'keep-alive'
}
