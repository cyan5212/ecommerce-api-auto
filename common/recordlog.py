import sys

from conf import setting
import logging
import os
import time
from logging.handlers import RotatingFileHandler  # 按文件大小滚动备份
import datetime

log_path = setting.FILE_PATH["LOG"]
os.makedirs(log_path, exist_ok=True)
logfile_name = os.path.join(log_path, "test.{}.log".format(time.strftime("%Y%m%d")))

# 日志格式：文件和控制台共用
LOG_FORMAT = '%(levelname)s - %(asctime)s - %(filename)s:%(lineno)d -[%(module)s:%(funcName)s] - %(message)s'


class LogColorFormatter(logging.Formatter):
    """控制台日志着色：只给级别名上色，其余文字保持主题默认色"""

    LEVEL_COLORS = {
        logging.DEBUG: "\033[90m",       # 灰
        logging.INFO: "\033[32m",        # 绿
        logging.WARNING: "\033[33m",     # 黄
        logging.ERROR: "\033[31m",       # 红
        logging.CRITICAL: "\033[1;31m",  # 加粗红
    }
    RESET = "\033[0m"

    def format(self, record):
        original = record.levelname
        color = self.LEVEL_COLORS.get(record.levelno)
        if color:
            record.levelname = "{}{}{}".format(color, original, self.RESET)
        try:
            return super().format(record)
        finally:
            record.levelname = original


class RecordLog:
    """日志模块"""

    def __init__(self):
        self.handle_overdue_log()

    def handle_overdue_log(self):
        """处理过期日志文件"""
        # 获取系统的当前时间
        now_time = datetime.datetime.now()
        # 日期偏移30天，最多保留30的日志文件，超过自动清理
        offset_date = datetime.timedelta(days=-30)
        # 获取前一天时间戳
        before_date = (now_time + offset_date).timestamp()
        # 找到目录下的文件
        files = os.listdir(log_path)
        for file in files:
            if os.path.splitext(file)[1]:
                filepath = os.path.join(log_path, file)
                file_create_time = os.path.getctime(filepath)  # 获取文件创建时间,返回时间戳
                # dateArray = datetime.datetime.fromtimestamp(file_createtime) #标准时间格式
                # print(dateArray.strftime("%Y--%m--%d %H:%M:%S"))
                if file_create_time < before_date:
                    os.remove(filepath)
                else:
                    continue

    def output_logging(self):
        """获取logger对象"""
        logger = logging.getLogger(__name__)
        # 防止重复打印日志
        if not logger.handlers:
            logger.setLevel(setting.LOG_LEVEL)
            log_format = logging.Formatter(LOG_FORMAT)
            # 日志输出到指定文件，滚动备份日志
            fh = RotatingFileHandler(filename=logfile_name, mode='a', maxBytes=5242880,
                                     backupCount=7,
                                     encoding='utf-8')  # maxBytes:控制单个日志文件的大小，单位是字节,backupCount:用于控制日志文件的数量

            fh.setLevel(setting.LOG_LEVEL)
            fh.setFormatter(log_format)
            # 将相应的handler添加在logger对象中
            logger.addHandler(fh)

            # 输出到控制台：用 stdout，默认的 stderr 会被 PyCharm 整行标红
            sh = logging.StreamHandler(sys.stdout)
            sh.setLevel(setting.STREAM_LOG_LEVEL)
            sh.setFormatter(LogColorFormatter(LOG_FORMAT))
            logger.addHandler(sh)
        return logger


apilog = RecordLog()
logs = apilog.output_logging()
