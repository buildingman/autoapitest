"""
断言工具模块
提供各种断言方法用于测试验证
"""
import json
from typing import Any, List, Dict, Union
from .logger import logger


class AssertionHelper:
    """断言辅助类"""
    
    @staticmethod
    def assert_status_code(response, expected_codes: Union[int, List[int]]):
        """
        断言响应状态码
        
        Args:
            response: 响应对象
            expected_codes: 期望的状态码或状态码列表
        """
        actual_code = response.status_code
        
        if isinstance(expected_codes, int):
            expected_codes = [expected_codes]
        
        assert actual_code in expected_codes, \
            f"状态码断言失败: 期望 {expected_codes}, 实际 {actual_code}"
        
        logger.info(f"状态码断言成功: {actual_code}")
    
    @staticmethod
    def assert_response_contains(response, expected_fields: List[str]):
        """
        断言响应包含指定字段
        
        Args:
            response: 响应对象
            expected_fields: 期望包含的字段列表
        """
        try:
            response_data = response.json()
        except (json.JSONDecodeError, ValueError):
            response_data = response.text
        
        for field in expected_fields:
            if isinstance(response_data, dict):
                assert field in response_data, \
                    f"响应字段断言失败: 响应中不包含字段 '{field}'"
            else:
                assert field in str(response_data), \
                    f"响应内容断言失败: 响应中不包含内容 '{field}'"
        
        logger.info(f"响应包含字段断言成功: {expected_fields}")
    
    @staticmethod
    def assert_response_not_contains(response, unexpected_fields: List[str]):
        """
        断言响应不包含指定字段
        
        Args:
            response: 响应对象
            unexpected_fields: 不期望包含的字段列表
        """
        if not unexpected_fields:
            return
        
        try:
            response_data = response.json()
        except (json.JSONDecodeError, ValueError):
            response_data = response.text
        
        for field in unexpected_fields:
            if isinstance(response_data, dict):
                assert field not in response_data, \
                    f"响应字段断言失败: 响应中不应包含字段 '{field}'"
            else:
                assert field not in str(response_data), \
                    f"响应内容断言失败: 响应中不应包含内容 '{field}'"
        
        logger.info(f"响应不包含字段断言成功: {unexpected_fields}")
    
    @staticmethod
    def assert_field_value(response, assertions: List[Dict[str, Any]]):
        """
        断言响应字段值
        
        Args:
            response: 响应对象
            assertions: 断言配置列表
        """
        if not assertions:
            return
        
        try:
            response_data = response.json()
        except (json.JSONDecodeError, ValueError):
            logger.warning("响应不是有效的JSON格式，跳过字段值断言")
            return
        
        for assertion in assertions:
            field = assertion.get("field")
            operator = assertion.get("operator")
            expected = assertion.get("expected")
            
            if not field or not operator:
                logger.warning(f"断言配置不完整，跳过: {assertion}")
                continue
            
            # 获取字段值，支持嵌套字段
            actual = AssertionHelper._get_nested_value(response_data, field)
            
            # 执行断言
            AssertionHelper._execute_assertion(actual, operator, expected, field)
    
    @staticmethod
    def _get_nested_value(data: Dict[str, Any], field_path: str) -> Any:
        """
        获取嵌套字段值
        
        Args:
            data: 数据字典
            field_path: 字段路径，支持点分隔的嵌套路径
            
        Returns:
            Any: 字段值
        """
        fields = field_path.split('.')
        current_data = data
        
        for field in fields:
            if isinstance(current_data, dict) and field in current_data:
                current_data = current_data[field]
            else:
                raise AssertionError(f"字段路径 '{field_path}' 不存在")
        
        return current_data
    
    @staticmethod
    def _execute_assertion(actual: Any, operator: str, expected: Any, field: str):
        """
        执行具体的断言操作
        
        Args:
            actual: 实际值
            operator: 操作符
            expected: 期望值
            field: 字段名
        """
        if operator == "==":
            assert actual == expected, \
                f"字段 '{field}' 值断言失败: 期望 {expected}, 实际 {actual}"
        elif operator == "!=":
            assert actual != expected, \
                f"字段 '{field}' 值断言失败: 不应等于 {expected}, 实际 {actual}"
        elif operator == ">":
            assert actual > expected, \
                f"字段 '{field}' 值断言失败: 期望大于 {expected}, 实际 {actual}"
        elif operator == ">=":
            assert actual >= expected, \
                f"字段 '{field}' 值断言失败: 期望大于等于 {expected}, 实际 {actual}"
        elif operator == "<":
            assert actual < expected, \
                f"字段 '{field}' 值断言失败: 期望小于 {expected}, 实际 {actual}"
        elif operator == "<=":
            assert actual <= expected, \
                f"字段 '{field}' 值断言失败: 期望小于等于 {expected}, 实际 {actual}"
        elif operator == "in":
            assert actual in expected, \
                f"字段 '{field}' 值断言失败: 期望 {actual} 在 {expected} 中"
        elif operator == "not_in":
            assert actual not in expected, \
                f"字段 '{field}' 值断言失败: 期望 {actual} 不在 {expected} 中"
        elif operator == "contains":
            assert expected in actual, \
                f"字段 '{field}' 值断言失败: 期望 {actual} 包含 {expected}"
        elif operator == "not_contains":
            assert expected not in actual, \
                f"字段 '{field}' 值断言失败: 期望 {actual} 不包含 {expected}"
        else:
            raise ValueError(f"不支持的断言操作符: {operator}")
        
        logger.info(f"字段 '{field}' 值断言成功: {actual} {operator} {expected}")


# 创建全局断言辅助实例
assertion_helper = AssertionHelper()