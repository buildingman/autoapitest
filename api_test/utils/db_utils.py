"""
PostgreSQL/Holo 数据库连接工具模块
提供 PostgreSQL 和 Holo 数据库的连接和查询功能

说明：
- Holo 数据库使用 PostgreSQL 协议，因此可以使用相同的客户端
- PostgreSQLClient: 通用的 PostgreSQL 数据库客户端
- HoloDBClient: HoloDBClient 是 PostgreSQLClient 的别名，专门用于 Holo 数据库
"""
import psycopg2
from psycopg2.extras import RealDictCursor
from psycopg2.extensions import connection as PgConnection
from typing import List, Dict, Any, Optional

# 兼容不同的导入方式
try:
    from utils.logger import logger
except ModuleNotFoundError:
    from logger import logger


class PostgreSQLClient:
    """PostgreSQL 数据库客户端类（同时支持 Holo 数据库）"""
    
    def __init__(self, host: str, port: int, database: str, user: str, password: str, db_type: str = "PostgreSQL"):
        """
        初始化 PostgreSQL/Holo 数据库连接
        
        Args:
            host: 数据库主机地址
            port: 数据库端口
            database: 数据库名称
            user: 用户名
            password: 密码
            db_type: 数据库类型标识（PostgreSQL 或 Holo），仅用于日志显示
        """
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password
        self.db_type = db_type
        self.connection: Optional[PgConnection] = None
        
    def connect(self):
        """建立数据库连接"""
        try:
            self.connection = psycopg2.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )
            logger.info(f"成功连接到 {self.db_type} 数据库: {self.database}")
        except Exception as e:
            logger.error(f"连接 {self.db_type} 数据库失败: {str(e)}")
            raise
    
    def close(self):
        """关闭数据库连接"""
        if self.connection:
            self.connection.close()
            logger.info(f"{self.db_type} 数据库连接已关闭")
    
    def query(self, sql: str, params: Optional[tuple] = None) -> List[Dict[str, Any]]:
        """
        执行查询语句
        
        Args:
            sql: SQL 查询语句
            params: 查询参数（可选）
            
        Returns:
            List[Dict[str, Any]]: 查询结果列表，每个元素为一个字典，
                                  字典的 key 为字段名，value 为对应的值
        
        Example:
            >>> client = PostgreSQLClient(host="localhost", port=5432, database="test", user="admin", password="xxx")
            >>> client.connect()
            >>> results = client.query("SELECT * FROM users WHERE id = %s", (1,))
            >>> print(results)
            [{'id': 1, 'name': '张三', 'age': 25}]
            >>> client.close()
        """
        if not self.connection:
            self.connect()
        
        cursor = None
        try:
            # 使用 RealDictCursor 自动将结果转换为字典
            assert self.connection is not None, "数据库连接未建立"
            cursor = self.connection.cursor(cursor_factory=RealDictCursor)
            cursor.execute(sql, params)
            
            # 获取查询结果并转换为普通字典列表
            results = cursor.fetchall()
            result_list = [dict(row) for row in results]
            
            logger.info(f"查询成功，返回 {len(result_list)} 条记录")
            logger.debug(f"执行 SQL: {sql}")
            
            return result_list
            
        except Exception as e:
            logger.error(f"查询执行失败: {str(e)}")
            logger.error(f"SQL 语句: {sql}")
            raise
            
        finally:
            if cursor:
                cursor.close()
    
    def execute(self, sql: str, params: Optional[tuple] = None) -> int:
        """
        执行更新/插入/删除语句
        
        Args:
            sql: SQL 执行语句
            params: 执行参数（可选）
            
        Returns:
            int: 受影响的行数
        """
        if not self.connection:
            self.connect()
        
        cursor = None
        try:
            assert self.connection is not None, "数据库连接未建立"
            cursor = self.connection.cursor()
            cursor.execute(sql, params)
            self.connection.commit()
            
            affected_rows = cursor.rowcount
            logger.info(f"执行成功，影响 {affected_rows} 行")
            logger.debug(f"执行 SQL: {sql}")
            
            return affected_rows
            
        except Exception as e:
            if self.connection:
                self.connection.rollback()
            logger.error(f"执行失败: {str(e)}")
            logger.error(f"SQL 语句: {sql}")
            raise
            
        finally:
            if cursor:
                cursor.close()
    
    def __enter__(self):
        """支持上下文管理器"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出上下文管理器时自动关闭连接"""
        self.close()


# HoloDBClient 是 PostgreSQLClient 的别名
# Holo 数据库使用 PostgreSQL 协议，因此可以直接使用 PostgreSQLClient
class HoloDBClient(PostgreSQLClient):
    """Holo 数据库客户端类（继承自 PostgreSQLClient）"""
    
    def __init__(self, host: str, port: int, database: str, user: str, password: str):
        """
        初始化 Holo 数据库连接
        
        Args:
            host: 数据库主机地址
            port: 数据库端口
            database: 数据库名称
            user: 用户名
            password: 密码
        """
        super().__init__(host, port, database, user, password, db_type="Holo")


# ==================== 便捷函数 ====================

def query_postgresql(sql: str, host: str, port: int, database: str,
                    user: str, password: str, params: Optional[tuple] = None) -> List[Dict[str, Any]]:
    """
    PostgreSQL 便捷查询函数，自动管理连接
    
    Args:
        sql: SQL 查询语句
        host: 数据库主机地址
        port: 数据库端口
        database: 数据库名称
        user: 用户名
        password: 密码
        params: 查询参数（可选）
        
    Returns:
        List[Dict[str, Any]]: 查询结果列表
        
    Example:
        >>> results = query_postgresql(
        ...     sql="SELECT * FROM users",
        ...     host="localhost",
        ...     port=5432,
        ...     database="test_db",
        ...     user="postgres",
        ...     password="password"
        ... )
    """
    with PostgreSQLClient(host, port, database, user, password) as client:
        return client.query(sql, params)


def query_holo(sql: str, host: str, port: int, database: str,
               user: str, password: str, params: Optional[tuple] = None) -> List[Dict[str, Any]]:
    """
    Holo 便捷查询函数，自动管理连接
    
    Args:
        sql: SQL 查询语句
        host: 数据库主机地址
        port: 数据库端口
        database: 数据库名称
        user: 用户名
        password: 密码
        params: 查询参数（可选）
        
    Returns:
        List[Dict[str, Any]]: 查询结果列表
        
    Example:
        >>> results = query_holo(
        ...     sql="SELECT * FROM users",
        ...     host="xxx.hologres.aliyuncs.com",
        ...     port=80,
        ...     database="test_db",
        ...     user="admin",
        ...     password="xxx"
        ... )
    """
    with HoloDBClient(host, port, database, user, password) as client:
        return client.query(sql, params)