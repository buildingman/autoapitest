import pytest
from service.student_api_service import StudentApiService
from service.user_center_api_service import UserCenter


@pytest.fixture(scope="module", autouse=True)
def server(request):
    global user_service, env, student_service
    
    env = request.config.getoption("--env")
    env = 'test'
    user_service = UserCenter('teacher',env)
    student_service = StudentApiService(env)

    if 'test' in env:
        res = user_service.student_login("xwgx222901","00111234")
        token = res.json()['data']['token']
        print(token,11111111111)
        student_service.set_headers({"authorization":f"Bearer {token}"})
        student_service.set_headers({'organizationid':"11"})

    elif env == 'prod':
        student_service.set_headers({'organizationid':"37"})
        student_service.set_headers({"authorization":'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxMDA4LCJ1c2VybmFtZSI6IuS_rue7p-S8nyIsInVzZXJfcGhvbmUiOiJPV0l6WkdSaVlqQTJOVGsyTldNMk4yVmxZVEl4TVRjMVlXTmxNVEppWkdJPSIsInVzZXJfc2Nob29sX2lkIjowLCJleHAiOjE3OTI3Mzc5NzIsImlhdCI6MTc2MDMzNzk3Mn0.v6zIrb4i2_Tg-gb_zmMK6ktiqtCVGJVZtVYlHloiAGc'})



class TestWrongQuestionBooks:
    """错题本相关测试"""

    def setup_class(self):
        """初始化学生API服务"""
        if 'test' in env:
            self.questionId='q1isaacqol034v'
            self.student_id=970
        elif 'prod' == env:
            pass
        pass
        
    
    def teardown_class(self):
        """测试类结束后执行的代码"""
        pass

    
    def test_get_wrong_question_book(self):
        """测试获取错题本列表"""
        # 使用默认参数调用
        response = student_service.get_wrong_question_list(page = 1, page_size = 6, phase = 3, subject = 2,
                               biz_tree_id = 80, biz_tree_node_id_list = [])

        # 验证响应状态码
        assert response.status_code == 200
        res_httpdata = response.json()
        assert res_httpdata['code'] == 0
        #断言错题本中有错题
        assert res_httpdata['data']['questions'] != []



    def test_add_wrong_question(self):
        """"测试添加错题"""
        #使用默认参数调用
        response = student_service.add_wrong_question(question_id = self.questionId,
                                                       reason_title = "", 
                                                       reason_sub_title = "",
                                                        reason_tag_list=[], wrong_question_source= 0, 
                                                        subject = 1, phase = 1)
        #验证响应状态码
        assert response.status_code == 200
        res_json=response.json()
        assert res_json['code'] == 0
        assert res_json['message'] == 'SUCCESS'


    def test_check_question_in_wrong_book(self):
        """测试题目是否在错题本"""
        response = student_service.check_question_in_wrong_book(question_id_list= [self.questionId], 
                                    student_id=self.student_id)
        #验证响应状态码
        assert response.status_code == 200
        res_json=response.json()
        assert res_json['code'] == 0

        check_result = res_json["data"]["checkResult"][0]
    
        assert check_result["isWrongQuestion"]==True, \
             f"断言该题目在错题本"
        # assert check_result["isWrongQuestion"] is False, \
            # f"断言该题目是否在错题本"
        # assert check_result["isWrongQuestion"] is True, \


    def test_delete_wrong_question(self):
        """测试移除错题本"""
        response = student_service.delete_wrong_question(question_id = self.questionId)
        #验证响应状态码
        assert response.status_code == 200
        res_json = response.json()
        assert res_json['code'] == 0
        assert res_json['message'] == 'SUCCESS'

    def test_check_question_in_wrong_book2(self):
        """测试题目是否在错题本"""
        response = student_service.check_question_in_wrong_book(question_id_list= [self.questionI], 
                                    student_id= 970)
        #验证响应状态码
        assert response.status_code == 200
        res_json=response.json()
        assert res_json['code'] == 0

        check_result = res_json["data"]["checkResult"][0]
    
        assert check_result["isWrongQuestion"]==False, \
             f"断言该题目不在错题本"
    
    def test_wenqian():
        pass


    


    
