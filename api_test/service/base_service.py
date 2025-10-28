"""
基础服务类
提供通用的API服务功能
"""
from typing import Dict, Any, Optional
from utils.http_client import HttpClient
from utils.logger import logger


class BaseService:
    """基础服务类"""
    
    def __init__(self, base_url: str, headers: Optional[Dict[str, str]] = None, verify_ssl: bool = False):
        """
        初始化基础服务
        
        Args:
            base_url: 基础URL
            headers: 请求头
            verify_ssl: 是否验证SSL证书
        """
        self.base_url = base_url
        self.client = HttpClient(base_url=base_url, headers=headers, verify_ssl=verify_ssl)
        logger.info(f"初始化服务: {self.__class__.__name__}")
        logger.info(f"基础URL: {base_url}")
    
    def set_headers(self, headers: Dict[str, str]):
        """
        设置请求头
        
        Args:
            headers: 请求头字典
        """
        self.client.set_headers(headers)
        logger.info(f"更新请求头: {headers}")
    
    def set_cookies(self, cookies: Dict[str, str]):
        """
        设置Cookie
        
        Args:
            cookies: Cookie字典
        """
        self.client.set_cookies(cookies)
        logger.info(f"更新Cookie: {cookies}")