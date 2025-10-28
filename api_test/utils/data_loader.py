"""
测试数据加载工具
用于加载和解析JSON测试数据文件
"""
import json
import os
from typing import Dict, List, Any
from .logger import logger


class DataLoader:
    """测试数据加载器"""
    
    def __init__(self, data_dir: str = "data"):
        """
        初始化数据加载器
        
        Args:
            data_dir: 数据文件目录
        """
        self.data_dir = data_dir
    
    def load_test_data(self, filename: str) -> Dict[str, Any]:
        """
        加载测试数据文件
        
        Args:
            filename: 数据文件名
            
        Returns:
            Dict[str, Any]: 测试数据字典
        """
        file_path = os.path.join(self.data_dir, filename)
        
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"测试数据文件不存在: {file_path}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            logger.info(f"成功加载测试数据文件: {file_path}")
            return data
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON解析错误: {e}")
            raise
        except Exception as e:
            logger.error(f"加载测试数据失败: {e}")
            raise
    
    def get_test_cases(self, filename: str, test_method: str) -> List[Dict[str, Any]]:
        """
        获取指定测试方法的测试用例
        
        Args:
            filename: 数据文件名
            test_method: 测试方法名
            
        Returns:
            List[Dict[str, Any]]: 测试用例列表
        """
        data = self.load_test_data(filename)
        
        if test_method not in data:
            logger.warning(f"测试方法 {test_method} 在文件 {filename} 中不存在")
            return []
        
        test_cases = data[test_method]
        logger.info(f"获取到 {len(test_cases)} 个测试用例: {test_method}")
        
        return test_cases
    
    def get_all_test_methods(self, filename: str) -> List[str]:
        """
        获取数据文件中所有的测试方法名
        
        Args:
            filename: 数据文件名
            
        Returns:
            List[str]: 测试方法名列表
        """
        data = self.load_test_data(filename)
        methods = list(data.keys())
        logger.info(f"文件 {filename} 包含测试方法: {methods}")
        
        return methods


# 创建全局数据加载器实例
data_loader = DataLoader()