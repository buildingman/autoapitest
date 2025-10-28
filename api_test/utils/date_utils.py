"""
日期工具函数模块
提供日期格式化、转换等功能
"""
from datetime import datetime
from typing import Optional


def get_current_date_str(format_str: str = "%Y%m%d") -> str:
    """
    获取当前日期并格式化为字符串
    
    Args:
        format_str: 日期格式字符串，默认为 %Y%m%d (例如: 20251013)
                   常用格式:
                   - %Y%m%d: 20251013
                   - %Y-%m-%d: 2025-10-13
                   - %Y/%m/%d: 2025/10/13
                   - %Y年%m月%d日: 2025年10月13日
    
    Returns:
        str: 格式化后的日期字符串
    
    Examples:
        >>> get_current_date_str()
        '20251013'
        
        >>> get_current_date_str("%Y-%m-%d")
        '2025-10-13'
        
        >>> get_current_date_str("%Y年%m月%d日")
        '2025年10月13日'
    """
    return datetime.now().strftime(format_str)


def get_current_datetime_str(format_str: str = "%Y%m%d%H%M%S") -> str:
    """
    获取当前日期时间并格式化为字符串
    
    Args:
        format_str: 日期时间格式字符串，默认为 %Y%m%d%H%M%S (例如: 20251013103000)
    
    Returns:
        str: 格式化后的日期时间字符串
    
    Examples:
        >>> get_current_datetime_str()
        '20251013103000'
        
        >>> get_current_datetime_str("%Y-%m-%d %H:%M:%S")
        '2025-10-13 10:30:00'
    """
    return datetime.now().strftime(format_str)


def format_date(date_obj: datetime, format_str: str = "%Y%m%d") -> str:
    """
    将datetime对象格式化为字符串
    
    Args:
        date_obj: datetime对象
        format_str: 日期格式字符串，默认为 %Y%m%d
    
    Returns:
        str: 格式化后的日期字符串
    
    Examples:
        >>> from datetime import datetime
        >>> dt = datetime(2025, 10, 13)
        >>> format_date(dt)
        '20251013'
    """
    return date_obj.strftime(format_str)