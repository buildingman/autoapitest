# """
# 教师API测试用例
# 测试教师相关的API接口
# """
# import pytest
# import json
# import os
# from service import student_api_service
# from service.teacher_api_service import StudentDataUploadService, TeacherApiService
# from service.user_center_api_service import UserCenter
# from utils.assertions import assertion_helper


# def load_test_data():
#     """加载测试数据"""
#     data_file = os.path.join("data", "teacher_api_test_data.json")
#     with open(data_file, 'r', encoding='utf-8') as f:
#         return json.load(f)


# @pytest.fixture(scope="module", autouse=True)
# def server(request):
#     global teacher_service, user_service, student_upload_service, env
    
#     env = request.config.getoption("--env")

#     student_upload_service = StudentDataUploadService(env)
#     teacher_service = TeacherApiService(env)
#     user_service = UserCenter('teacher',env)
#     res = user_service.teacher_login("13524066626","996007")
    
#     token = res.json()['data']['token']
#     teacher_service.set_headers({"authorization":f"Bearer {token}"})
    
#     test_data = load_test_data()



# #测试用例举例

# class TestTeacherApi:
#     panel = {}

#     """教师API测试类"""
#     def setup_class(self):
#         """测试类初始化"""
#         # self.service = TeacherApiService()
#         self.test_data = load_test_data()

#         pass
        
#     def teardown_class(self):
#         """测试类结束时需要执行的代码"""
#         # self.service = TeacherApiService()
#         # self.test_data = load_test_data()
#         pass
    
#     @pytest.mark.parametrize("test_case", load_test_data().get("test_get_answer_panel", []))
#     def test_get_answer_panel(self, test_case):
#         """测试获取答题面板接口"""
#         # 获取测试数据
#         request_data = test_case["request_data"]
#         expected_result = test_case["expected_result"]
        
#         # 调用接口
#         response = teacher_service.get_answer_panel(**request_data)
        
#         # 验证结果
#         assertion_helper.assert_status_code(response, expected_result["status_code"])
#         assertion_helper.assert_response_contains(response, expected_result["response_contains"])
#         assertion_helper.assert_response_not_contains(response, expected_result["response_not_contains"])
#         assertion_helper.assert_field_value(response, expected_result["assertions"])
    
#     def test_get_answer_panel_default(self):
#         """测试获取答题面板接口 - 默认参数"""
#         response = teacher_service.get_answer_panel()
#         assert response.status_code == 200
        
#         response_json = response.json()
        
#         TestTeacherApi.panel = response_json['data']['panel'][0]
        
#         print(TestTeacherApi.panel)
#         assert "code" in response_json
#         assert "data" in response_json
#         assert response_json["code"] == 0
        
        
#     def test_get_answer_panel_with_keyword(self):
#         """测试获取答题面板接口 - 带关键词"""
        
#         print(TestTeacherApi.panel)
#         response = teacher_service.get_answer_panel(keyword="数学", page_size=50)
#         assert response.status_code == 200
        
#         response_json = response.json()
#         assert "code" in response_json
#         assert response_json["code"] == 0
    
