"""
PostgreSQL/Holo 数据库工具使用示例
"""
from db_utils import PostgreSQLClient, HoloDBClient, query_postgresql, query_holo


# ============ 示例 1: 使用 PostgreSQLClient 类（推荐用于多次查询）============
def example_postgresql_with_class():
    """使用 PostgreSQLClient 类进行数据库操作"""
    
    # 初始化 PostgreSQL 数据库连接
    client = PostgreSQLClient(
        host="hgprecn-cn-3ic4ey8rp004-cn-beijing-vpc-st.hologres.aliyuncs.com",
        port=80,
        database="study",
        user="",
        password=""
    )
    
    try:
        # 连接数据库
        client.connect()
        
        # 示例 1: 简单查询
        results = client.query("SELECT * FROM users LIMIT 10")
        print(f"查询结果: {results}")
        # 输出示例: [{'id': 1, 'name': '张三', 'age': 25}, {'id': 2, 'name': '李四', 'age': 30}]
        
        # 示例 2: 带参数的查询（防止SQL注入）
        user_id = 1
        results = client.query("SELECT * FROM users WHERE id = %s", (user_id,))
        print(f"用户信息: {results}")
        
        # 示例 3: 复杂查询
        results = client.query("""
            SELECT u.id, u.name, o.order_id, o.amount
            FROM users u
            LEFT JOIN orders o ON u.id = o.user_id
            WHERE u.age > %s
            ORDER BY u.id
            LIMIT %s
        """, (18, 20))
        
        # 遍历结果
        for row in results:
            print(f"ID: {row['id']}, 姓名: {row['name']}, 订单号: {row.get('order_id', 'N/A')}")
        
        # 示例 4: 执行更新操作
        affected_rows = client.execute(
            "UPDATE users SET age = %s WHERE id = %s",
            (26, 1)
        )
        print(f"更新了 {affected_rows} 行数据")
        
    finally:
        # 关闭连接
        client.close()


# ============ 示例 2: 使用 HoloDBClient 类 ============
def example_holo_with_class():
    """使用 HoloDBClient 类进行 Holo 数据库操作"""
    
    # 初始化 Holo 数据库连接
    client = HoloDBClient(
        host="hgprecn-cn-3ic4ey8rp004-cn-beijing-vpc-st.hologres.aliyuncs.com",
        port=80,
        database="study",
        user="",
        password=""
    )
    
    try:
        # 连接数据库
        client.connect()
        
        # 查询数据（用法与 PostgreSQL 相同）
        results = client.query("SELECT * FROM ods_learning_data LIMIT 10")
        print(f"查询结果: {results}")
        
    finally:
        # 关闭连接
        client.close()


# ============ 示例 3: 使用上下文管理器（自动管理连接）============
def example_postgresql_with_context_manager():
    """使用 with 语句自动管理 PostgreSQL 连接"""
    
    with PostgreSQLClient(
        host="localhost",
        port=5432,
        database="your_database",
        user="postgres",
        password="your_password"
    ) as client:
        # 查询数据
        results = client.query("SELECT * FROM products WHERE price > %s", (100,))
        
        for product in results:
            print(f"产品: {product['name']}, 价格: {product['price']}")
    
    # 离开 with 块后，连接自动关闭


def example_holo_with_context_manager():
    """使用 with 语句自动管理 Holo 连接"""
    
    # 使用 with 语句，会自动连接和关闭数据库
    with HoloDBClient(
        host="your-holo-instance.hologres.aliyuncs.com",
        port=80,
        database="your_database",
        user="your_username",
        password="your_password"
    ) as client:
        # 查询数据
        results = client.query("SELECT * FROM products WHERE price > %s", (100,))
        
        for product in results:
            print(f"产品: {product['name']}, 价格: {product['price']}")
    
    # 离开 with 块后，连接自动关闭


# ============ 示例 4: 使用便捷函数（适用于单次查询）============
def example_postgresql_quick_function():
    """使用 PostgreSQL 便捷函数进行快速查询"""
    
    results = query_postgresql(
        sql="SELECT * FROM orders WHERE status = %s ORDER BY created_at DESC LIMIT 10",
        host="localhost",
        port=5432,
        database="your_database",
        user="postgres",
        password="your_password",
        params=('completed',)
    )
    
    print(f"获取到 {len(results)} 条订单记录")
    for order in results:
        print(f"订单ID: {order['order_id']}, 金额: {order['amount']}, 状态: {order['status']}")


def example_holo_quick_function():
    """使用 Holo 便捷函数进行快速查询"""
    
    results = query_holo(
        sql="SELECT * FROM orders WHERE status = %s ORDER BY created_at DESC LIMIT 10",
        host="your-holo-instance.hologres.aliyuncs.com",
        port=80,
        database="your_database",
        user="your_username",
        password="your_password",
        params=('completed',)
    )
    
    print(f"获取到 {len(results)} 条订单记录")
    for order in results:
        print(f"订单ID: {order['order_id']}, 金额: {order['amount']}, 状态: {order['status']}")


# ============ 示例 5: 在 pytest 测试中使用 ============
def example_in_pytest():
    """在测试用例中使用数据库查询"""
    
    # 可以在 conftest.py 中创建 PostgreSQL fixture
    # @pytest.fixture
    # def pg_client():
    #     client = PostgreSQLClient(
    #         host=os.getenv("PG_HOST", "localhost"),
    #         port=int(os.getenv("PG_PORT", 5432)),
    #         database=os.getenv("PG_DATABASE"),
    #         user=os.getenv("PG_USER"),
    #         password=os.getenv("PG_PASSWORD")
    #     )
    #     yield client
    #     client.close()
    
    # 可以在 conftest.py 中创建 Holo fixture
    # @pytest.fixture
    # def holo_client():
    #     client = HoloDBClient(
    #         host=os.getenv("HOLO_HOST"),
    #         port=int(os.getenv("HOLO_PORT", 80)),
    #         database=os.getenv("HOLO_DATABASE"),
    #         user=os.getenv("HOLO_USER"),
    #         password=os.getenv("HOLO_PASSWORD")
    #     )
    #     yield client
    #     client.close()
    
    # 在测试用例中使用 PostgreSQL
    # def test_pg_user_data(pg_client):
    #     results = pg_client.query("SELECT * FROM users WHERE id = %s", (1,))
    #     assert len(results) > 0
    #     assert results[0]['name'] is not None
    
    # 在测试用例中使用 Holo
    # def test_holo_user_data(holo_client):
    #     results = holo_client.query("SELECT * FROM users WHERE id = %s", (1,))
    #     assert len(results) > 0
    #     assert results[0]['name'] is not None
    pass


# ============ 示例 6: 数据处理示例 ============
def example_data_processing():
    """查询数据并进行处理"""
    
    # 可以使用 PostgreSQLClient 或 HoloDBClient
    with PostgreSQLClient(
        host="localhost",
        port=5432,
        database="your_database",
        user="postgres",
        password="your_password"
    ) as client:
        # 查询用户数据
        users = client.query("SELECT id, name, email, age FROM users")
        
        # 数据处理示例
        # 1. 筛选年龄大于 25 的用户
        adult_users = [user for user in users if user['age'] > 25]
        
        # 2. 按年龄分组统计
        from collections import defaultdict
        age_groups = defaultdict(int)
        for user in users:
            age_range = f"{user['age']//10*10}-{user['age']//10*10+9}"
            age_groups[age_range] += 1
        
        print(f"年龄分布: {dict(age_groups)}")
        
        # 3. 提取特定字段
        user_emails = [user['email'] for user in users]
        print(f"用户邮箱列表: {user_emails}")


if __name__ == "__main__":
    print("PostgreSQL/Holo 数据库工具使用示例")
    print("=" * 60)
    
    # 取消注释以下行来运行示例（记得先配置正确的数据库连接信息）
    
    # PostgreSQL 示例
    # example_postgresql_with_class()
    # example_postgresql_with_context_manager()
    # example_postgresql_quick_function()
    
    # Holo 示例
    # example_holo_with_class()
    # example_holo_with_context_manager()
    # example_holo_quick_function()
    example_holo_with_class()
    # 通用示例
    # example_data_processing()