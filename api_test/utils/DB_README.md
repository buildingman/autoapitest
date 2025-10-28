# PostgreSQL/Holo 数据库连接工具使用说明

## 📦 安装依赖

首先需要安装 psycopg2 依赖：

```bash
pip install -r requirements.txt
```

或者单独安装：

```bash
pip install --trusted-host pypi.tuna.tsinghua.edu.cn -i https://pypi.tuna.tsinghua.edu.cn/simple psycopg2-binary
```

## 🚀 快速开始

### PostgreSQL 数据库

#### 方式 1: 使用 PostgreSQLClient 类（推荐）

```python
from utils.holo_db import PostgreSQLClient

# 创建数据库客户端
client = PostgreSQLClient(
    host="localhost",
    port=5432,
    database="your_database",
    user="postgres",
    password="your_password"
)

# 连接并查询
client.connect()
results = client.query("SELECT * FROM users LIMIT 10")
print(results)
# 输出: [{'id': 1, 'name': '张三', 'age': 25}, {'id': 2, 'name': '李四', 'age': 30}]

client.close()
```

#### 方式 2: 使用上下文管理器（自动管理连接）

```python
from utils.holo_db import PostgreSQLClient

with PostgreSQLClient(
    host="localhost",
    port=5432,
    database="your_database",
    user="postgres",
    password="your_password"
) as client:
    results = client.query("SELECT * FROM users WHERE age > %s", (18,))
    for user in results:
        print(f"姓名: {user['name']}, 年龄: {user['age']}")
# 自动关闭连接
```

#### 方式 3: 使用便捷函数（单次查询）

```python
from utils.holo_db import query_postgresql

results = query_postgresql(
    sql="SELECT * FROM orders WHERE status = %s",
    host="localhost",
    port=5432,
    database="your_database",
    user="postgres",
    password="your_password",
    params=('completed',)
)
```

### Holo 数据库

#### 方式 1: 使用 HoloDBClient 类（推荐）

```python
from utils.holo_db import HoloDBClient

# 创建数据库客户端
client = HoloDBClient(
    host="your-instance.hologres.aliyuncs.com",
    port=80,
    database="your_database",
    user="your_username",
    password="your_password"
)

# 连接并查询
client.connect()
results = client.query("SELECT * FROM users LIMIT 10")
print(results)
# 输出: [{'id': 1, 'name': '张三', 'age': 25}, {'id': 2, 'name': '李四', 'age': 30}]

client.close()
```

#### 方式 2: 使用上下文管理器（自动管理连接）

```python
from utils.holo_db import HoloDBClient

with HoloDBClient(
    host="your-instance.hologres.aliyuncs.com",
    port=80,
    database="your_database",
    user="your_username",
    password="your_password"
) as client:
    results = client.query("SELECT * FROM users WHERE age > %s", (18,))
    for user in results:
        print(f"姓名: {user['name']}, 年龄: {user['age']}")
# 自动关闭连接
```

#### 方式 3: 使用便捷函数（单次查询）

```python
from utils.holo_db import query_holo

results = query_holo(
    sql="SELECT * FROM orders WHERE status = %s",
    host="your-instance.hologres.aliyuncs.com",
    port=80,
    database="your_database",
    user="your_username",
    password="your_password",
    params=('completed',)
)
```

## 📋 查询结果格式

查询方法返回一个列表，列表中每个元素是一个字典：

```python
[
    {'id': 1, 'name': '张三', 'age': 25, 'email': 'zhangsan@example.com'},
    {'id': 2, 'name': '李四', 'age': 30, 'email': 'lisi@example.com'},
    {'id': 3, 'name': '王五', 'age': 28, 'email': 'wangwu@example.com'}
]
```

- **字典的 key**: 数据库字段名
- **字典的 value**: 对应字段的值

## 🔧 主要功能

### 1. 查询数据 - `query()`

```python
# 基本查询
results = client.query("SELECT * FROM users")

# 带参数查询（防止SQL注入）
results = client.query("SELECT * FROM users WHERE id = %s", (1,))

# 多参数查询
results = client.query(
    "SELECT * FROM users WHERE age > %s AND city = %s",
    (25, '北京')
)
```

### 2. 执行更新 - `execute()`

```python
# 插入数据
affected = client.execute(
    "INSERT INTO users (name, age) VALUES (%s, %s)",
    ('张三', 25)
)

# 更新数据
affected = client.execute(
    "UPDATE users SET age = %s WHERE id = %s",
    (26, 1)
)

# 删除数据
affected = client.execute(
    "DELETE FROM users WHERE id = %s",
    (1,)
)
```

## 💡 在测试用例中使用

### PostgreSQL

在 `testcase/conftest.py` 中创建 fixture：

```python
import pytest
import os
from utils.holo_db import PostgreSQLClient

@pytest.fixture
def pg_client():
    """PostgreSQL 数据库客户端 fixture"""
    client = PostgreSQLClient(
        host=os.getenv("PG_HOST", "localhost"),
        port=int(os.getenv("PG_PORT", 5432)),
        database=os.getenv("PG_DATABASE", "your_database"),
        user=os.getenv("PG_USER", "postgres"),
        password=os.getenv("PG_PASSWORD", "your_password")
    )
    client.connect()
    yield client
    client.close()
```

在测试用例中使用：

```python
def test_query_user_data(pg_client):
    """测试查询用户数据"""
    results = pg_client.query("SELECT * FROM users WHERE id = %s", (1,))
    
    assert len(results) > 0
    assert results[0]['name'] is not None
    assert results[0]['age'] > 0
```

### Holo

在 `testcase/conftest.py` 中创建 fixture：

```python
import pytest
import os
from utils.holo_db import HoloDBClient

@pytest.fixture
def holo_client():
    """Holo 数据库客户端 fixture"""
    client = HoloDBClient(
        host=os.getenv("HOLO_HOST", "your-default-host"),
        port=int(os.getenv("HOLO_PORT", 80)),
        database=os.getenv("HOLO_DATABASE", "your_database"),
        user=os.getenv("HOLO_USER", "your_user"),
        password=os.getenv("HOLO_PASSWORD", "your_password")
    )
    client.connect()
    yield client
    client.close()
```

在测试用例中使用：

```python
def test_query_user_data(holo_client):
    """测试查询用户数据"""
    results = holo_client.query("SELECT * FROM users WHERE id = %s", (1,))
    
    assert len(results) > 0
    assert results[0]['name'] is not None
    assert results[0]['age'] > 0
```

## 🔒 安全建议

1. **使用参数化查询**: 始终使用 `%s` 占位符和参数元组，避免 SQL 注入
2. **环境变量**: 将数据库凭证存储在环境变量中，不要硬编码
3. **连接池**: 对于高并发场景，建议使用连接池

## 📝 完整示例

参考 `utils/holo_db_example.py` 文件查看更多使用示例。

## ⚠️ 注意事项

### PostgreSQL
1. 默认端口通常是 5432
2. 查询结果自动转换为字典格式，方便访问
3. 使用上下文管理器可以自动管理连接的打开和关闭
4. 所有数据库操作都会记录日志

### Holo
1. Holo 数据库使用 PostgreSQL 协议
2. 默认端口通常是 80
3. HoloDBClient 内部实际使用的是 PostgreSQLClient
4. 用法与 PostgreSQL 完全相同

## 🆚 PostgreSQL vs Holo

| 特性 | PostgreSQL | Holo |
|------|-----------|------|
| 客户端类 | `PostgreSQLClient` | `HoloDBClient` |
| 便捷函数 | `query_postgresql()` | `query_holo()` |
| 默认端口 | 5432 | 80 |
| 协议 | PostgreSQL | PostgreSQL |
| 用法 | 完全相同 | 完全相同 |

## 🔗 类继承关系

```
PostgreSQLClient (基类)
    ↓
HoloDBClient (继承自 PostgreSQLClient)
```

HoloDBClient 继承自 PostgreSQLClient，因此拥有完全相同的功能和接口。