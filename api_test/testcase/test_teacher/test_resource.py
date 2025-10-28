"""
主流程相关测试用例
测试教师相关的API接口
"""
import time
import pytest
from service.teacher_api_service import TeacherApiService #教师相关接口
from service.user_center_api_service import UserCenter #登录用的

@pytest.fixture(scope="module", autouse=True)
def server(request):
    global teacher_service, user_service, student_upload_service, env
    env = request.config.getoption("--env")
    env = 'test'
    teacher_service = TeacherApiService(env) #实例化教师接口
    user_service = UserCenter('teacher',env)

    if 'test' in env:
        res = user_service.teacher_login("13524066626","996007")
        token = res.json()['data']['token']
        teacher_service.set_headers({"authorization":f"Bearer {token}"})
    elif env == 'prod':
        teacher_service.set_headers({'organizationid':"37"})
        teacher_service.set_headers({"authorization":'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxMDA4LCJ1c2VybmFtZSI6IuS_rue7p-S8nyIsInVzZXJfcGhvbmUiOiJPV0l6WkdSaVlqQTJOVGsyTldNMk4yVmxZVEl4TVRjMVlXTmxNVEppWkdJPSIsInVzZXJfc2Nob29sX2lkIjowLCJleHAiOjE3OTI3Mzc5NzIsImlhdCI6MTc2MDMzNzk3Mn0.v6zIrb4i2_Tg-gb_zmMK6ktiqtCVGJVZtVYlHloiAGc'})


class TestTeacherResource:
    """教师资源相关接口"""
    recource_id = 0
    recource_id2 = 0

    def setup_class(self):
        if env == 'prod':
             pass
        elif 'test' in env:
            self.student_groups =[
                            {
                                "groupType": 2,
                                "groupId": 43,
                                "studentIds": [
                                    2224,
                                    2225,
                                    2226
                                ],
                                "startTime": int(time.time()),
                                "deadline": int(time.time())+60*60*24
                            }
                        ]
        print("\n开始执行教师资源相关接口测试用例")
    
    def teardown_class(self):
        print("\n教师资源相关接口测试用例执行完毕")
    

    def test_search_resource(self):
        """教师端-资源搜索"""
        res = teacher_service.get_teacher_resource_list(grade=[],subject=[],page=1,page_size=10)
        assert res.status_code == 200
        assert res.json()['code'] == 0
        assert res.json()['data']['resources'] != []
        TestTeacherResource.recource_id = res.json()['data']['resources'][0]['resourceId'] #保存一个资源ID，供后续接口调用
        TestTeacherResource.recource_id2 = res.json()['data']['resources'][1]['resourceId'] #保存一个资源ID，供后续接口调用


    def test_creat_resource_task(self):
        """教师端-创建资源任务"""
        res = teacher_service.create_task_management(subject=2, task_type=40, task_name="10月16日数学资源作",teacher_comment="", resources=[{
                                                    "resourceId": TestTeacherResource.recource_id,
                                                    "resourceType": 104,
                                                    "resourceSubIds": [
                                                        TestTeacherResource.recource_id, TestTeacherResource.recource_id2
                                                    ]
                                                }], 
                                                    student_groups=self.student_groups)
        assert res.status_code == 200
        assert res.json()['code'] == 0

    def test_get_resource_task_list(self):
        """教师端-获取资源任务列表"""
        res = teacher_service.get_resource_task_report_detail(passign_id=923, task_id=619412195990573)
        assert res.status_code == 200
        assert res.json()['code'] == 0
        assert res.json()['data']['tasks'] != []