"""
装饰器工具模块
提供各种装饰器用于简化代码
"""
import functools
from typing import Any, Callable, Optional
from .logger import logger


def api_log(func: Callable) -> Callable:
    """
    API接口日志装饰器
    自动记录接口调用信息和参数
    
    Args:
        func: 被装饰的函数
        
    Returns:
        Callable: 装饰后的函数
    """
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        # 获取函数名和类名
        class_name = self.__class__.__name__
        method_name = func.__name__
        
        # 记录方法调用开始
        logger.info(f"开始调用 {class_name}.{method_name}")
        
        # 记录参数信息（过滤掉self）
        if args or kwargs:
            logger.info(f"调用参数: args={args}, kwargs={kwargs}")
        
        try:
            # 执行原函数
            result = func(self, *args, **kwargs)
            
            # 记录调用成功
            logger.info(f"成功完成 {class_name}.{method_name}")
            
            return result
            
        except Exception as e:
            # 记录调用失败
            logger.error(f"调用失败 {class_name}.{method_name}: {str(e)}")
            raise
    
    return wrapper


def api_method(url_path: Optional[str] = None):
    """
    API方法装饰器
    自动记录接口URL和请求信息，并将URL注入到方法中
    
    Args:
        url_path: API路径（如果提供，会自动注入到方法中）
        
    Returns:
        装饰器函数
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):
            # 获取函数名和类名
            class_name = self.__class__.__name__
            method_name = func.__name__
            
            # 如果装饰器提供了URL，将其注入到kwargs中
            if url_path:
                kwargs['_api_url'] = url_path
                full_url = f"{self.base_url}{url_path}"
            else:
                # 尝试从函数内部获取URL（如果第一个参数是URL）
                if args and isinstance(args[0], str) and args[0].startswith('/'):
                    full_url = f"{self.base_url}{args[0]}"
                else:
                    full_url = f"{self.base_url}/[动态URL]"
            
            # 记录接口调用信息
            logger.info(f"调用接口: {full_url}")
            logger.info(f"方法: {class_name}.{method_name}")
            
            # 记录请求参数（过滤掉内部参数）
            filtered_kwargs = {k: v for k, v in kwargs.items()
                             if not k.startswith('_') and k not in ['self']}
            if filtered_kwargs:
                logger.info(f"请求参数: {filtered_kwargs}")
            
            try:
                # 执行原函数
                result = func(self, *args, **kwargs)
                
                # 记录调用成功（响应信息由http_client记录）
                logger.info(f"接口调用完成: {method_name}")
                
                return result
                
            except Exception as e:
                # 记录调用失败
                logger.error(f"接口调用失败 {method_name}: {str(e)}")
                raise
        
        return wrapper
    return decorator


def log_execution_time(func: Callable) -> Callable:
    """
    执行时间记录装饰器
    记录函数执行时间
    
    Args:
        func: 被装饰的函数
        
    Returns:
        Callable: 装饰后的函数
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        import time
        
        start_time = time.time()
        
        try:
            result = func(*args, **kwargs)
            execution_time = time.time() - start_time
            logger.info(f"{func.__name__} 执行时间: {execution_time:.3f}秒")
            return result
            
        except Exception as e:
            execution_time = time.time() - start_time
            logger.error(f"{func.__name__} 执行失败，耗时: {execution_time:.3f}秒")
            raise
    
    return wrapper


def retry_on_failure(max_retries: int = 3, delay: float = 1.0):
    """
    失败重试装饰器
    在函数执行失败时自动重试
    
    Args:
        max_retries: 最大重试次数
        delay: 重试间隔时间（秒）
        
    Returns:
        装饰器函数
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            import time
            
            last_exception = None
            
            for attempt in range(max_retries + 1):
                try:
                    if attempt > 0:
                        logger.info(f"重试 {func.__name__} (第{attempt}次)")
                        time.sleep(delay)
                    
                    return func(*args, **kwargs)
                    
                except Exception as e:
                    last_exception = e
                    if attempt < max_retries:
                        logger.warning(f"{func.__name__} 执行失败，将在{delay}秒后重试: {str(e)}")
                    else:
                        logger.error(f"{func.__name__} 重试{max_retries}次后仍然失败: {str(e)}")
            
            # 如果所有重试都失败，抛出最后一个异常
            if last_exception:
                raise last_exception
            else:
                raise RuntimeError(f"{func.__name__} 执行失败")
        
        return wrapper
    return decorator