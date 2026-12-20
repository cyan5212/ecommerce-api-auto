import pymysql

from common.recordlog import logs
from conf.operationConfig import OperationConfig

conf = OperationConfig()


class ConnectMysql:
    """基于 pymysql 封装的 MySQL 连接工具，用于数据库落库断言与后置脏数据清理"""

    def __init__(self):
        mysql_conf = {
            'host': conf.get_section_mysql('host'),
            'port': int(conf.get_section_mysql('port')),
            'user': conf.get_section_mysql('username'),
            'password': conf.get_section_mysql('password'),
            'database': conf.get_section_mysql('database'),
        }
        self.conn = None
        self.cursor = None
        try:
            self.conn = pymysql.connect(**mysql_conf, charset='utf8')
            self.cursor = self.conn.cursor(cursor=pymysql.cursors.DictCursor)
            logs.info(
                "成功连接到 MySQL --- host：%s | port：%s | db：%s"
                % (mysql_conf['host'], mysql_conf['port'], mysql_conf['database'])
            )
        except Exception as e:
            logs.error(f"MySQL 连接异常：{e}")

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
        return True

    def query_all(self, sql):
        try:
            self.cursor.execute(sql)
            self.conn.commit()
            res = self.cursor.fetchall()
            values = [list(item.values()) for item in res]
            for val in values:
                return [val]
        except Exception as e:
            logs.error(f"MySQL 查询异常：{e}")
        finally:
            self.close()

    def delete(self, sql):
        try:
            self.cursor.execute(sql)
            self.conn.commit()
            logs.info('数据库清理删除成功')
        except Exception as e:
            logs.error(f"MySQL 删除异常：{e}")
        finally:
            self.close()
