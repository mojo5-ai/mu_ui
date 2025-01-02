import pymysql
from config.config import MYSQL_CONFIG


class MySQLConnection:
    def __init__(self, host, user, password, database, port, charset):
        """
        初始化数据库连接配置
        :param host: 数据库地址
        :param user: 数据库用户名
        :param password: 数据库密码
        :param database: 数据库名称
        :param port: 数据库端口
        :param charset: 字符编码
        """
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port
        self.charset = charset

        self.conn = pymysql.connect(host=MYSQL_CONFIG['host'], user=MYSQL_CONFIG['username'],
                                    password=MYSQL_CONFIG['password'],database=MYSQL_CONFIG['database'],
                                    port=int(MYSQL_CONFIG['port']),charset=MYSQL_CONFIG['charset'])
        self.cursor = self.conn.cursor()

    def execute_sql(self, sql, params=None):
        """
        执行SQL语句
        :param sql: SQL语句
        :param params: SQL参数元组，默认为None
        :return: 受影响的行数
        """
        try:
            if params:
                self.cursor.execute(sql, params)
            else:
                self.cursor.execute(sql)
            self.conn.commit()
            return self.cursor.rowcount
        except Exception as e:
            print(f"执行SQL时发生错误: {e}")
            self.conn.rollback()

    def fetch_all(self, sql:str, params=None):
        """
        查询所有数据
        :param sql: SQL语句
        :param params: SQL参数元组，默认为None
        :return: 查询结果列表
        """
        try:
            if params:
                self.cursor.execute(sql, params)
            else:
                self.cursor.execute(sql)
            return self.cursor.fetchall()
        except Exception as e:
            print(f"查询数据时发生错误: {e}")

    def fetch_one(self, sql, params=None):
        """
        查询单条数据
        :param sql: SQL语句
        :param params: SQL参数元组，默认为None
        :return: 查询结果第一条数据
        """
        try:
            if params:
                self.cursor.execute(sql, params)
            else:
                self.cursor.execute(sql)
            return self.cursor.fetchone()
        except Exception as e:
            print(f"查询单条数据时发生错误: {e}")

    def close(self):
        """
        关闭数据库连接和游标
        """
        self.cursor.close()
        self.conn.close()


# 示例用法
if __name__ == "__main__":
    mug_db = MySQLConnection(host=MYSQL_CONFIG['host'], user=MYSQL_CONFIG['username'],
                             password=MYSQL_CONFIG['password'], database=MYSQL_CONFIG['database'],
                             port=MYSQL_CONFIG['port'], charset=MYSQL_CONFIG['charset'])

    sql = "SELECT * FROM mu_oms.oms_sys_order AS a WHERE a.channel_order_code = '112-2136449-7970654'"
    print(mug_db.execute_sql(sql))
    print(mug_db.fetch_all(sql))
    mug_db.close()
