"""
HTTP客户端封装模块
封装requests库，提供统一的HTTP请求接口
"""
import json
import time
import requests
from typing import Dict, Any, Optional
from .logger import logger


class HttpClient:
    """HTTP客户端类"""
    
    def __init__(self, base_url: str = "", headers: Optional[Dict[str, str]] = None, timeout: int = 30, verify_ssl: bool = False):
        """
        初始化HTTP客户端
        
        Args:
            base_url: 基础URL
            headers: 默认请求头
            timeout: 请求超时时间
            verify_ssl: 是否验证SSL证书
        """
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.timeout = timeout
        self.verify_ssl = verify_ssl
        
        # 设置默认请求头
        default_headers = {
            'Content-Type': 'application/json',
            'User-Agent': 'AutoTest/1.0'
        }
        if headers:
            default_headers.update(headers)
        self.session.headers.update(default_headers)
    
    def _log_request(self, method: str, url: str, **kwargs):
        """记录请求信息"""
        logger.info(f"请求方法: {method}")
        logger.info(f"请求URL: {url}")
        
        if 'headers' in kwargs and kwargs['headers']:
            logger.info(f"请求头: {json.dumps(kwargs['headers'], ensure_ascii=False, indent=2)}")
        
        if 'params' in kwargs and kwargs['params']:
            logger.info(f"请求参数: {json.dumps(kwargs['params'], ensure_ascii=False, indent=2)}")
        
        if 'json' in kwargs and kwargs['json']:
            logger.info(f"请求体(JSON): {json.dumps(kwargs['json'], ensure_ascii=False, indent=2)}")
        
        if 'data' in kwargs and kwargs['data']:
            logger.info(f"请求体(Data): {kwargs['data']}")
    
    def _log_response(self, response: requests.Response, elapsed_time: float):
        """记录响应信息"""
        logger.info(f"响应状态码: {response.status_code}")
        logger.info(f"响应时间: {elapsed_time:.3f}秒")
        logger.info(f"响应头: {json.dumps(dict(response.headers), ensure_ascii=False, indent=2)}")
        
        try:
            response_json = response.json()
            logger.info(f"响应体: {json.dumps(response_json, ensure_ascii=False, indent=2)}")
        except (json.JSONDecodeError, ValueError):
            logger.info(f"响应体(文本): {response.text}")
    
    def _make_request(self, method: str, url: str, **kwargs) -> requests.Response:
        """
        发送HTTP请求
        
        Args:
            method: 请求方法
            url: 请求URL
            **kwargs: 其他请求参数
            
        Returns:
            requests.Response: 响应对象
        """
        # 构建完整URL
        if not url.startswith('http'):
            url = f"{self.base_url}{url}"
        
        # 设置超时时间和SSL验证
        kwargs.setdefault('timeout', self.timeout)
        kwargs.setdefault('verify', self.verify_ssl)
        
        # 记录请求信息
        self._log_request(method, url, **kwargs)
        
        # 发送请求并计时
        start_time = time.time()
        try:
            response = self.session.request(method, url, **kwargs)
            elapsed_time = time.time() - start_time
            
            # 记录响应信息
            self._log_response(response, elapsed_time)
            
            return response
            
        except requests.exceptions.RequestException as e:
            elapsed_time = time.time() - start_time
            logger.error(f"请求失败: {str(e)}")
            logger.error(f"请求耗时: {elapsed_time:.3f}秒")
            raise
    
    def get(self, url: str, params: Optional[Dict[str, Any]] = None, **kwargs) -> requests.Response:
        """
        发送GET请求
        
        Args:
            url: 请求URL
            params: 查询参数
            **kwargs: 其他请求参数
            
        Returns:
            requests.Response: 响应对象
        """
        return self._make_request('GET', url, params=params, **kwargs)
    
    def post(self, url: str, data: Any = None, json: Optional[Dict[str, Any]] = None, **kwargs) -> requests.Response:
        """
        发送POST请求
        
        Args:
            url: 请求URL
            data: 请求体数据
            json: JSON格式请求体
            **kwargs: 其他请求参数
            
        Returns:
            requests.Response: 响应对象
        """
        return self._make_request('POST', url, data=data, json=json, **kwargs)
    
    def put(self, url: str, data: Any = None, json: Optional[Dict[str, Any]] = None, **kwargs) -> requests.Response:
        """
        发送PUT请求
        
        Args:
            url: 请求URL
            data: 请求体数据
            json: JSON格式请求体
            **kwargs: 其他请求参数
            
        Returns:
            requests.Response: 响应对象
        """
        return self._make_request('PUT', url, data=data, json=json, **kwargs)
    
    def delete(self, url: str, **kwargs) -> requests.Response:
        """
        发送DELETE请求
        
        Args:
            url: 请求URL
            **kwargs: 其他请求参数
            
        Returns:
            requests.Response: 响应对象
        """
        return self._make_request('DELETE', url, **kwargs)
    
    def patch(self, url: str, data: Any = None, json: Optional[Dict[str, Any]] = None, **kwargs) -> requests.Response:
        """
        发送PATCH请求
        
        Args:
            url: 请求URL
            data: 请求体数据
            json: JSON格式请求体
            **kwargs: 其他请求参数
            
        Returns:
            requests.Response: 响应对象
        """
        return self._make_request('PATCH', url, data=data, json=json, **kwargs)
    
    def set_headers(self, headers: Dict[str, str]):
        """
        设置请求头
        
        Args:
            headers: 请求头字典
        """
        self.session.headers.update(headers)
    
    def set_cookies(self, cookies: Dict[str, str]):
        """
        设置Cookie
        
        Args:
            cookies: Cookie字典
        """
        self.session.cookies.update(cookies)