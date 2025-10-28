"""
主流程相关测试用例
测试教师相关的API接口
"""
import time
import pytest
from datetime import datetime, timedelta
from service.teacher_api_service import StudentDataUploadService, TeacherApiService
from service.user_center_api_service import UserCenter
from utils.db_utils import HoloDBClient

@pytest.fixture(scope="module", autouse=True)
def server(request):
    global teacher_service, user_service, student_upload_service, env
    
    env = request.config.getoption("--env")
    env = 'test'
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


class TestCourseRelated:
    def setup_class(self):
        """测试类初始化"""
        if 'test' in env:
            self.create_data = {
                            "subject": 2,
                            "taskType": 10,
                            "taskName": "1.1.1 集合的概念等",
                            "bizTreeId": 80,
                            "teacherComment": "",
                            "resources": [
                                {
                                    "resourceType": 101,
                                    "resourceId": "597179549955333",
                                    "resourceExtra": {
                                        "firstLevelBizTreeNodeId": 5938,
                                        "firstLevelBizTreeNodeName": "集合与常用逻辑用语",
                                        "firstLevelBizTreeNodeSerialPath": "1",
                                        "lastLevelBizTreeNodeId": 5972,
                                        "lastLevelBizTreeNodeName": "集合的概念",
                                        "lastLevelBizTreeNodeSerialPath": "1.1.1"
                                    }
                                },
                                {
                                    "resourceType": 102,
                                    "resourceId": "369",
                                    "resourceExtra": {
                                        "firstLevelBizTreeNodeId": 5938,
                                        "firstLevelBizTreeNodeName": "集合与常用逻辑用语",
                                        "firstLevelBizTreeNodeSerialPath": "1",
                                        "lastLevelBizTreeNodeId": 5972,
                                        "lastLevelBizTreeNodeName": "集合的概念",
                                        "lastLevelBizTreeNodeSerialPath": "1.1.1"
                                    }
                                }
                            ],
                            "studentGroups": [
                                {
                                    "groupType": 2,
                                    "groupId": 60,
                                    "studentIds": [
                                        968,
                                        969,
                                        970,
                                        971,
                                        972,
                                        973,
                                        974,
                                        975,
                                        976,
                                        977,
                                        978,
                                        979,
                                        980
                                    ],
                                    "startTime": int(time.time()),
                                    "deadline": int(time.time())+60*60*24
                                }
                            ]
                        }
            self.task_id = 618797732432941
            self.assign_id = 907
        
    def teardown_class(self):
        """测试类结束时需要执行的代码"""
        pass
    
    def test_get_biz_tree(self): 
        '''获取教材树'''   
        res = teacher_service.get_chapter_tree_list(subject=2)
        biz_tree_id = res.json()['data'][0]['bizTreeId']
        assert res.status_code==200 # type: ignore
        assert res.json()['data'] != []
        
    def test_get_biz_tree_detail(self):
        '''获取教材中的节点'''
        #获取教材树
        res = teacher_service.get_chapter_tree_list(subject=2)
        biz_tree_id = res.json()['data'][0]['bizTreeId']
        #获取教材中的节点
        res = teacher_service.get_chapter_tree_detail(biz_tree_id=biz_tree_id)
        biz_tree_node_id = res.json()['data']['bizTreeDetail']['bizTreeNodeChildren'][0]['bizTreeNodeChildren'][0]['bizTreeNodeChildren'][0]['bizTreeNodeId']

        assert res.status_code==200 # type: ignore
        assert res.json()['data']['bizTreeDetail']['bizTreeNodeChildren'][0] != []
    
    def test_get_teacher_detail(self):
        '''获取老师信息'''
        #获取老师所属下的班级
        res = teacher_service.get_teacher_detail()
        class_id = res.json()['data']['teacherJobInfos'][0]['jobInfos'][0]['jobClass'][0]['jobClass']
        assert res.status_code==200 # type: ignore
        assert res.json()['data']['teacherJobInfos'] != []


    def test_create_course(self):
        '''创建课程任务'''
        res = teacher_service.create_task_management(biz_tree_id=self.create_data['bizTreeId'],teacher_comment = '',student_groups = self.create_data['studentGroups'],resources =self.create_data['resources'],
        task_type = self.create_data['taskType'],task_name = self.create_data['taskName'], subject = self.create_data['subject'])

        res.status_code==200 # type: ignore
        res.json()['message'] == 'success' # type: ignore
    
    def test_search_task(self):
        '''查询最近布置任务'''
        
        res = teacher_service.get_latest_tasks_report(subject = 2)
        assert res.json()['data']['tasks'][0]['taskName'] == self.create_data['taskName']
    
    def test_search_task_weekly(self):
        '''查询最近一周布置任务'''
        # 获取当天日期和7天前的日期
        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
        
        res = teacher_service.get_task_report_list_v2(subject = 2, task_tpye = 0, page = 1, page_size = 10, group_id = 0
                                                    , start_date = start_date, end_date = end_date, group_type = 0)
        
        assert res.json()['data']['tasks'][0]['taskName'] == self.create_data['taskName']                                  

    def test_task_comm(self):
        '''查询任务报告内容'''
        res = teacher_service.get_resource_task_report(task_id = self.task_id, assign_id = self.assign_id)
        assert res.json()['data']['resourceReports'] != []
    
    
    def test_report_detail(self):
        '''查询任务报告详情'''
        res = teacher_service.get_task_report_detail_v2(task_id = self.task_id, assign_id = self.assign_id)
        recoures_id = res.json()['data']['detail']['resourceReports'][0]['resourceId']
        assert res.json()['data']['detail']['resourceReports'] != []

        #查询指定报告详情
        res = teacher_service.get_task_report_detail_v2(task_id = self.task_id, assign_id = self.assign_id, resource_id = recoures_id)
        assert res.json()['data']['detail']['resourceReports'] != []

    def test_get_task_class_answer(self):
        '''查询班级答题情况'''
        res = teacher_service.get_task_report_answers(all_questions=True, sortBy='answerCount', sortType='desc',
                                                      page=1, page_size=100, assign_id=self.assign_id, task_id=self.task_id)
        assert res.json()['data']['totalCount'] >= 0
        pass
    