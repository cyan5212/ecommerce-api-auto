import base64
import calendar
import datetime
import hashlib
import random
import re
import time
from hashlib import sha1

from common.readyaml import ReadYamlData


class DebugTalk:
    """供 YAML 中 ${函数名(参数)} 通过 getattr 反射热加载调用的动态函数库"""

    def __init__(self):
        self.read = ReadYamlData()

    def get_extract_data(self, node_name, randoms=None):
        """
        读取 extract.yaml 中提取的关联变量：
        - 不传 randoms：直接返回一级节点的值
        - randoms 为数字字符串：0 随机取一项；-1 逗号拼接全串；-2 返回列表；>=1 按 1-based 索引取值
        - randoms 为非数字字符串：按字典二级键取值（例如 Cookie 下的具体键）
        """
        data = self.read.get_extract_yaml(node_name)
        if randoms is not None and bool(re.compile(r'^[-+]?[0-9]*\.?[0-9]+([eE][-+]?[0-9]+)?$').match(randoms)):
            randoms = int(randoms)
            data_value = {
                randoms: self.get_extract_order_data(data, randoms),
                0: random.choice(data),
                -1: ','.join(data),
                -2: ','.join(data).split(','),
            }
            data = data_value[randoms]
        else:
            data = self.read.get_extract_yaml(node_name, randoms)
        return data

    def get_extract_order_data(self, data, randoms):
        """按 1-based 顺序索引读取列表中的指定元素"""
        if randoms not in [0, -1, -2]:
            return data[randoms - 1]

    def md5_encryption(self, params):
        """参数 MD5 加密"""
        enc_data = hashlib.md5()
        enc_data.update(params.encode(encoding="utf-8"))
        return enc_data.hexdigest()

    def sha1_encryption(self, params):
        """参数 SHA1 加密"""
        enc_data = sha1()
        enc_data.update(params.encode(encoding="utf-8"))
        return enc_data.hexdigest()

    def base64_encryption(self, params):
        """Base64 编码"""
        return base64.b64encode(params.encode("utf-8")).decode("utf-8")

    def timestamp(self):
        """获取当前 10 位秒级时间戳"""
        return int(time.time())

    def timestamp_thirteen(self):
        """获取当前 13 位毫秒级时间戳"""
        return int(time.time() * 1000)

    def start_time(self):
        """获取当前时间前 1 天标准时间"""
        return (datetime.datetime.now() - datetime.timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S")

    def end_time(self):
        """获取当前标准时间"""
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def start_forward_time(self):
        """获取前 15 天日期"""
        return (datetime.datetime.now() - datetime.timedelta(days=15)).strftime("%Y-%m-%d")

    def start_after_time(self):
        """获取后 7 天日期"""
        return (datetime.datetime.now() + datetime.timedelta(days=7)).strftime("%Y-%m-%d")

    def end_year_time(self):
        """获取当天日期（年月日）"""
        return datetime.datetime.now().strftime("%Y-%m-%d")

    def today_zero_tenstamp(self):
        """获取当天 00:00:00 的 10 位时间戳"""
        return int(time.mktime(datetime.date.today().timetuple()))

    def today_zero_stamp(self):
        """获取当天 00:00:00 的 13 位时间戳"""
        return int(time.mktime(datetime.date.today().timetuple())) * 1000

    def month_start_time(self):
        """获取本月第一天日期"""
        now = datetime.datetime.now()
        return datetime.datetime(now.year, now.month, 1).strftime("%Y-%m-%d")

    def month_end_time(self):
        """获取本月最后一天日期"""
        now = datetime.datetime.now()
        last_day = calendar.monthrange(now.year, now.month)[1]
        return datetime.datetime(now.year, now.month, last_day).strftime("%Y-%m-%d")

    def get_baseurl(self, host):
        """读取 config.ini 中的环境域名"""
        from conf.operationConfig import OperationConfig
        return OperationConfig().get_section_for_data('api_envi', host)
