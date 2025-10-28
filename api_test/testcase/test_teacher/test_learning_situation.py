"""
学情相关测试用例
测试教师相关的API接口
"""
import pytest
from service.teacher_api_service import StudentDataUploadService, TeacherApiService
from service.user_center_api_service import UserCenter
from utils.db_utils import HoloDBClient
from utils.logger import logger
import time
from utils.date_utils import get_current_date_str

@pytest.fixture(scope="module", autouse=True)
def server(request):
    global teacher_service, user_service, student_upload_service, env
    
    env = request.config.getoption("--env")

    student_upload_service = StudentDataUploadService(env)
    teacher_service = TeacherApiService(env)
    user_service = UserCenter('teacher',env)

    
    if 'test' in env:
        res = user_service.teacher_login("13524066626","996007")
        token = res.json()['data']['token']
        teacher_service.set_headers({"authorization":f"Bearer {token}"})
    elif env == 'prod':
        teacher_service.set_headers({'organizationid':"37"})
        teacher_service.set_headers({"authorization":'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxMDA4LCJ1c2VybmFtZSI6IuS_rue7p-S8nyIsInVzZXJfcGhvbmUiOiJPV0l6WkdSaVlqQTJOVGsyTldNMk4yVmxZVEl4TVRjMVlXTmxNVEppWkdJPSIsInVzZXJfc2Nob29sX2lkIjowLCJleHAiOjE3OTI3Mzc5NzIsImlhdCI6MTc2MDMzNzk3Mn0.v6zIrb4i2_Tg-gb_zmMK6ktiqtCVGJVZtVYlHloiAGc'})


#学情相关测试用例
class TestUploadLearningData:
    
    """教师API测试类"""
    def setup_class(self):
        """测试类初始化"""
        if 'test' in env:
            self.classroom_id = '86977009049145022'
            self.school_id = 11
            self.client = HoloDBClient(
                        host="hgprecn-cn-3ic4ey8rp004-cn-beijing-vpc-st.hologres.aliyuncs.com",
                        port=80,
                        database="study",
                        user="",
                        password=""
                        )
        elif 'prod' == env:
            self.classroom_id = '86977438545885648'
            self.school_id = 37
            self.client = HoloDBClient(
                        host="hgprecn-cn-s114e5guc002-cn-beijing-vpc-st.hologres.aliyuncs.com",
                        port=80,
                        database="study",
                        user="",
                        password=""
                        )
            
        # 连接数据库
        self.client.connect()

        
    def teardown_class(self):
        """测试类结束时需要执行的代码"""
        self.client.close()

    
    def test_upload_learning_data(self):
        '''上报学情数据，且holo库数据检查'''
        
        s_id = int(time.time())
        res = student_upload_service.upload_student_learning_data(student_id=s_id, school_id=self.school_id)
        res_data = res.json()
        assert res_data['code'] == 0
        time.sleep(10)
        date_str = get_current_date_str()
        results = self.client.query("SELECT * FROM ods_learning_data where student_id=%s and date=%s LIMIT 1", (s_id, date_str, ))
        logger.info(f"查询到的学情数据: {results}")
        assert results[0]['student_id'] == s_id
        
    
    def test_learning_tag(self):
        '''获取关注列表'''
        res = teacher_service.get_behavior_category(classroom_id=self.classroom_id)
        assert res.json()['data']['attentionList'] != []
        
    
    def test_learning_student_list(self):
        '''获取学情的学生列表'''
        res = teacher_service.get_latest_behavior(classroom_id=self.classroom_id)
        assert res.json()['data']['allStudentsList'] != []

