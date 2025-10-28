# 接口自动化测试框架

基于pytest的接口自动化测试框架，支持数据驱动测试、详细日志记录和HTML报告生成。

## 项目结构

```
api_test/
├── data/                           # 测试数据目录
│   ├── __init__.py
│   └── teacher_api_test_data.json  # 教师API测试数据
├── report/                         # 测试报告目录
│   └── report.html                # HTML测试报告
├── testcase/                       # 测试用例目录
│   ├── __init__.py
│   ├── conftest.py                # pytest配置文件
│   ├── test_teacher/              # 教师端测试用例
│   │   └── test_teacher_api.py
│   └── test_student/              # 学生端测试用例
│       └── test_student_api.py
├── service/                        # 服务层目录
│   ├── __init__.py
│   ├── base_service.py            # 基础服务类
│   ├── teacher_api_service.py     # 教师API服务类（3400+行，200+接口）
│   ├── student_api_service.py     # 学生API服务类
│   └── user_center_api_service.py # 用户中心API服务类
├── utils/                          # 工具类目录
│   ├── __init__.py
│   ├── logger.py                  # 日志工具
│   ├── http_client.py             # HTTP客户端封装
│   ├── data_loader.py             # 数据加载器
│   ├── assertions.py              # 断言工具
│   ├── decorators.py              # 装饰器工具
│   ├── db_utils.py                # 数据库工具（PostgreSQL/Holo）
│   ├── DB_README.md               # 数据库使用说明
│   ├── feishu_notifier.py         # 飞书通知工具
│   └── db_example.py              # 数据库使用示例
├── logs/                           # 日志文件目录
├── requirements.txt                # 依赖包列表
├── pytest.ini                     # pytest配置文件
├── run_tests.py                   # 测试运行脚本
├── README.md                       # 项目说明文档
├── OPTIMIZATION_SUMMARY.md         # 装饰器优化总结
└── PROJECT_SUMMARY.md              # 项目总结文档
```

## 功能特性

- **数据驱动测试**: 支持JSON格式的测试数据，一个接口可配置多组测试数据
- **详细日志记录**: 自动记录请求/响应信息、执行时间等
- **装饰器优化**: 使用装饰器自动记录接口调用信息，减少重复代码
- **灵活断言**: 支持状态码、响应字段、字段值等多种断言方式
- **HTML报告**: 生成详细的HTML测试报告
- **模块化设计**: 清晰的分层架构，易于维护和扩展
- **多环境支持**: 支持test/test2/test3/test4/prod多环境配置
- **数据库支持**: 集成PostgreSQL和Holo数据库连接工具
- **接口丰富**: 教师端200+个API接口，涵盖完整业务流程
- **CI/CD集成**: 支持Jenkins自动化测试和飞书消息通知

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 1. 运行所有测试

```bash
pytest
```

### 2. 运行指定测试文件

```bash
pytest testcase/test_teacher_api.py
```

### 3. 运行指定测试方法

```bash
pytest testcase/test_teacher_api.py::TestTeacherApi::test_get_answer_panel_default
```

### 4. 生成HTML报告

```bash
pytest --html=report/report.html --self-contained-html
```

### 5. 并行执行测试

```bash
pytest -n auto
```

## 测试数据格式

测试数据采用JSON格式，结构如下：

```json
{
  "test_method_name": [
    {
      "test_name": "测试用例名称",
      "description": "测试用例描述",
      "request_data": {
        "param1": "value1",
        "param2": "value2"
      },
      "expected_result": {
        "status_code": 200,
        "response_contains": ["field1", "field2"],
        "response_not_contains": ["error"],
        "assertions": [
          {
            "field": "code",
            "operator": "==",
            "expected": 0
          }
        ]
      }
    }
  ]
}
```

## 简化的测试用例编写

### 核心理念
- ✅ 直接实例化service类
- ✅ 从JSON文件读取测试数据
- ✅ 直接调用方法进行测试
- ✅ 使用断言工具验证结果

### 简化的测试用例示例

```python
import pytest
import json
from service.teacher_api_service import TeacherApiService
from utils.assertions import assertion_helper

def load_test_data():
    """加载测试数据"""
    with open("data/teacher_api_test_data.json", 'r', encoding='utf-8') as f:
        return json.load(f)

class TestTeacherApi:
    def setup_class(self):
        """测试类初始化"""
        self.service = TeacherApiService()
        self.test_data = load_test_data()
    
    @pytest.mark.parametrize("test_case", load_test_data().get("test_get_answer_panel", []))
    def test_get_answer_panel(self, test_case):
        """测试获取答题面板接口 - 数据驱动"""
        # 获取测试数据
        request_data = test_case["request_data"]
        expected_result = test_case["expected_result"]
        
        # 调用接口
        response = self.service.get_answer_panel(**request_data)
        
        # 验证结果
        assertion_helper.assert_status_code(response, expected_result["status_code"])
        assertion_helper.assert_response_contains(response, expected_result["response_contains"])
        assertion_helper.assert_field_value(response, expected_result["assertions"])
```

## 添加新的测试接口

### 1. 创建服务类

在`service/`目录下创建新的服务类，继承`BaseService`，使用装饰器简化日志记录：

```python
from .base_service import BaseService
from utils.decorators import api_method

class NewApiService(BaseService):
    def __init__(self):
        super().__init__("https://api.example.com")
    
    @api_method("/api/endpoint")
    def new_api_method(self, param1, param2, **kwargs):
        """新的API方法"""
        # URL由装饰器自动注入，无需重复定义
        url = kwargs.get('_api_url', '/api/endpoint')
        return self.client.get(url, params={
            "param1": param1,
            "param2": param2
        })
```

### 装饰器使用说明

框架提供了多种装饰器来简化开发：

#### @api_method 装饰器
自动记录接口调用信息并注入URL，无需手动添加日志代码和重复定义URL：

```python
@api_method("/api/path")  # 指定API路径，自动注入到方法中
def api_function(self, param1, param2, **kwargs):
    # 装饰器会自动:
    # - 记录接口URL、方法名、请求参数
    # - 将URL注入到kwargs['_api_url']中
    # - 记录调用开始和完成状态
    url = kwargs.get('_api_url')  # 获取装饰器注入的URL
    return self.client.get(url, params={"param1": param1})
```

**两种URL使用模式：**

1. **固定URL模式** - 装饰器提供URL
```python
@api_method("/api/users")
def get_users(self, **kwargs):
    url = kwargs.get('_api_url')  # 使用装饰器注入的URL
    return self.client.get(url)
```

2. **动态URL模式** - 方法内构建URL
```python
@api_method()  # 不指定URL
def get_user(self, user_id, **kwargs):
    url = f"/api/users/{user_id}"  # 动态构建URL
    return self.client.get(url)
```

#### 其他可用装饰器

```python
from utils.decorators import api_log, log_execution_time, retry_on_failure

@log_execution_time  # 记录执行时间
@retry_on_failure(max_retries=3)  # 失败重试
@api_method("/api/path")
def robust_api_call(self):
    return self.client.get("/api/path")
```

### 2. 创建测试数据

在`data/`目录下创建对应的JSON测试数据文件：

```json
{
  "test_new_api_method": [
    {
      "test_name": "测试新接口_正常参数",
      "description": "使用正常参数测试新接口",
      "request_data": {
        "param1": "value1",
        "param2": "value2"
      },
      "expected_result": {
        "status_code": 200,
        "response_contains": ["data", "code"],
        "assertions": [
          {
            "field": "code",
            "operator": "==",
            "expected": 0
          }
        ]
      }
    }
  ]
}
```

### 3. 创建测试用例

在`testcase/`目录下创建测试用例文件，使用简化的方法：

```python
import pytest
import json
from service.new_api_service import NewApiService
from utils.assertions import assertion_helper

def load_test_data():
    with open("data/new_api_test_data.json", 'r', encoding='utf-8') as f:
        return json.load(f)

class TestNewApi:
    def setup_class(self):
        self.service = NewApiService()
    
    @pytest.mark.parametrize("test_case", load_test_data().get("test_new_api_method", []))
    def test_new_api_method(self, test_case):
        # 获取测试数据
        request_data = test_case["request_data"]
        expected_result = test_case["expected_result"]
        
        # 调用接口
        response = self.service.new_api_method(**request_data)
        
        # 验证结果
        assertion_helper.assert_status_code(response, expected_result["status_code"])
        assertion_helper.assert_response_contains(response, expected_result["response_contains"])
        assertion_helper.assert_field_value(response, expected_result["assertions"])
```

## 日志说明

- 控制台日志: INFO级别及以上
- 文件日志: DEBUG级别及以上，保存在`logs/`目录
- 每次请求都会记录：
  - 请求方法、URL、参数
  - 响应状态码、响应时间
  - 响应内容

## 示例接口

框架已包含多个API服务的完整实现：

### 教师端API（200+接口）
- **域名**: `https://gw-tch.{env}.xiaoluxue.cn/teacher-api`（支持多环境）
- **主要模块**:
  - 基础信息接口（教师详情、班级学生等）
  - 课程表管理接口
  - 学生行为管理接口
  - 学科小组管理接口
  - 任务管理接口（创建、更新、删除任务）
  - 任务报告接口（答题统计、正确率等）
  - 消息管理接口
  - 反馈管理接口
  - 资源管理接口
  - 数据看板接口

### 学生端API
- **域名**: `https://gw-stu.{env}.xiaoluxue.cn`（支持多环境）

### 用户中心API
- **功能**: 教师/学生登录接口
- **支持**: 多环境配置、自动Token管理

## 装饰器优化效果

使用装饰器前：
```python
def get_data(self, param1, param2):
    url = "/api/data"  # 重复定义URL
    logger.info(f"调用接口: {self.base_url}{url}")
    logger.info(f"请求参数: {{'param1': {param1}, 'param2': {param2}}}")
    return self.client.get(url, params={"param1": param1, "param2": param2})
```

使用装饰器后：
```python
@api_method("/api/data")  # URL在装饰器中定义
def get_data(self, param1, param2, **kwargs):
    url = kwargs.get('_api_url')  # 自动注入，无需重复定义
    return self.client.get(url, params={"param1": param1, "param2": param2})
```

优化效果：
- ✅ 代码更简洁，减少50%以上的重复代码
- ✅ 统一的日志格式和记录方式
- ✅ 自动记录接口URL、方法名、参数等信息
- ✅ URL自动注入，避免重复定义
- ✅ 支持固定URL和动态URL两种模式
- ✅ 装饰器与方法内容保持一致
- ✅ 易于维护和扩展

### 测试URL注入功能

运行测试脚本验证URL注入效果：
```bash
python test_url_injection.py
```

## 相关文档

- [`OPTIMIZATION_SUMMARY.md`](OPTIMIZATION_SUMMARY.md) - 装饰器优化详细说明
- [`PROJECT_SUMMARY.md`](PROJECT_SUMMARY.md) - 项目架构和设计总结
- [`utils/DB_README.md`](utils/DB_README.md) - 数据库工具使用文档
- [`QUICK_START.md`](QUICK_START.md) - Jenkins和飞书快速配置指南
- [`JENKINS_FEISHU_SETUP.md`](JENKINS_FEISHU_SETUP.md) - Jenkins和飞书完整配置

## 注意事项

1. 确保网络连接正常，能够访问目标API
2. 根据实际API情况调整请求头和认证信息
3. 测试数据中的敏感信息请妥善处理
4. 建议在测试环境中运行，避免影响生产数据
5. 使用装饰器时注意导入正确的模块
6. 多环境切换时注意检查配置是否正确
7. 使用数据库功能前需先安装 psycopg2-binary 依赖
8. SSL证书验证已默认关闭，生产环境请谨慎使用

## CI/CD集成

### Jenkins + 飞书自动化报告

框架已集成Jenkins和飞书通知功能，支持自动运行测试并将结果推送到飞书群组。

#### 🚀 快速开始
- **5分钟快速配置**: 查看 [`QUICK_START.md`](QUICK_START.md)
- **完整配置指南**: 查看 [`JENKINS_FEISHU_SETUP.md`](JENKINS_FEISHU_SETUP.md)

#### ✨ 功能特性
- ✅ 自动运行测试并生成HTML报告
- ✅ 测试结果实时推送到飞书群组
- ✅ 点击飞书消息直接查看详细报告
- ✅ 支持失败用例详情展示
- ✅ 支持多环境配置（dev/test/prod）

#### 📊 飞书通知效果

测试完成后，飞书群会收到包含以下信息的消息卡片：
- 测试统计（总计、通过、失败、跳过）
- 执行耗时
- 失败用例详情（前5个）
- 可点击的"查看详细报告"按钮

#### 🔧 使用脚本运行

项目提供了 [`run_tests.py`](run_tests.py) 脚本，支持：
```bash
# 本地运行（生成本地报告）
python run_tests.py

# Jenkins环境（自动发送飞书通知）
python run_tests.py  # 会自动检测Jenkins环境
```

#### 📚 相关文档
- [`QUICK_START.md`](QUICK_START.md) - 5分钟快速开始指南
- [`JENKINS_FEISHU_SETUP.md`](JENKINS_FEISHU_SETUP.md) - 完整配置和故障排查
- [`JENKINS_CONFIG.md`](JENKINS_CONFIG.md) - Jenkins详细配置说明
- [`run_tests.py`](run_tests.py) - 测试运行脚本

## 数据库支持

框架集成了 PostgreSQL 和 Holo 数据库连接工具，支持数据验证和查询。

### 快速使用

```python
from utils.db_utils import PostgreSQLClient, HoloDBClient

# PostgreSQL 数据库
with PostgreSQLClient(
    host="localhost",
    port=5432,
    database="your_database",
    user="postgres",
    password="your_password"
) as client:
    results = client.query("SELECT * FROM users WHERE id = %s", (1,))
    print(results)

# Holo 数据库
with HoloDBClient(
    host="your-instance.hologres.aliyuncs.com",
    port=80,
    database="your_database",
    user="your_username",
    password="your_password"
) as client:
    results = client.query("SELECT * FROM users")
    print(results)
```

### 详细文档

查看 [`utils/DB_README.md`](utils/DB_README.md) 了解完整使用说明和API文档。

## 多环境支持

框架支持多环境配置，可通过参数轻松切换测试环境：

```python
from service.teacher_api_service import TeacherApiService

# 测试环境
service_test = TeacherApiService(env='test')

# 测试2环境
service_test2 = TeacherApiService(env='test2')

# 生产环境
service_prod = TeacherApiService(env='prod')
```

支持的环境：
- `test` - 测试环境
- `test2` - 测试2环境
- `test3` - 测试3环境
- `test4` - 测试4环境
- `prod` - 生产环境

## 扩展功能

- ✅ 支持多环境配置（test/test2/test3/test4/prod）
- ✅ 支持API认证（Token、Bearer等）
- ✅ 支持数据库验证（PostgreSQL/Holo）
- ✅ 支持Jenkins CI/CD集成
- ✅ 支持飞书消息通知
- ✅ 支持Mock服务
- ✅ 支持性能测试
- ✅ 支持SSL证书验证控制