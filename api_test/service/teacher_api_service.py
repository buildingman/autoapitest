
"""
教师API服务类
提供教师相关的API接口
"""
import time
from typing import Dict, Any, Optional, List, Union
import requests
from .base_service import BaseService
from utils.decorators import api_method


class TeacherApiServiceRecorce(BaseService):
    """教师API服务类"""
    
    def __init__(self, env):
        """初始化教师API服务"""
        headers = {
                "Content-Type": "application/json",
                "User-Agent": "AutoTest/1.0",
                "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo2NzQsInVzZXJuYW1lIjoi5L-u57un5LyfIiwidXNlcl9waG9uZSI6Ill6RTBOR1EzTVRrNFltRmpaVE00TlRJeE5URmtZbVF3WldRM1lXSXpOVEk9IiwidXNlcl9zY2hvb2xfaWQiOjAsImV4cCI6MTc2MDY2ODU3MiwiaWF0IjoxNzU4ODY4NTcyfQ.nG7Gm1aDCghEplVtvH7x_rQ_Gq0l8qnAQcKluBJNWuk",
                "OrganizationId": "11",
                "userTypeId": "2",
                "X-Request-Id": "bbq_test_123"
            }
        if env == 'test':
            base_url = "https://gw-tch.test.xiaoluxue.cn/teacher-resource"
        elif env == 'test2':
            base_url = "https://gw-tch.test2.xiaoluxue.cn/teacher-api"
        elif env == 'test3':
            base_url = "https://gw-tch.test3.xiaoluxue.cn/teacher-api"
        elif env == 'test4':
            base_url = "https://gw-tch.test4.xiaoluxue.cn/teacher-api"
        elif env == 'prod':
            base_url = "https://gw-tch.xiaoluxue.com/teacher-api"
        # 禁用SSL验证以避免证书问题
        super().__init__(base_url, headers, verify_ssl=False)

    


class TeacherApiService(BaseService):
    """教师API服务类"""
    
    def __init__(self, env):
        """初始化教师API服务"""
        headers = {
                "Content-Type": "application/json",
                "User-Agent": "AutoTest/1.0",
                "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo2NzQsInVzZXJuYW1lIjoi5L-u57un5LyfIiwidXNlcl9waG9uZSI6Ill6RTBOR1EzTVRrNFltRmpaVE00TlRJeE5URmtZbVF3WldRM1lXSXpOVEk9IiwidXNlcl9zY2hvb2xfaWQiOjAsImV4cCI6MTc2MDY2ODU3MiwiaWF0IjoxNzU4ODY4NTcyfQ.nG7Gm1aDCghEplVtvH7x_rQ_Gq0l8qnAQcKluBJNWuk",
                "OrganizationId": "11",
                "userTypeId": "2",
                "X-Request-Id": "bbq_test_123"
            }
        if env == 'test':
            base_url = "https://gw-tch.test.xiaoluxue.cn/teacher-api"
        elif env == 'test2':
            base_url = "https://gw-tch.test2.xiaoluxue.cn/teacher-api"
        elif env == 'test3':
            base_url = "https://gw-tch.test3.xiaoluxue.cn/teacher-api"
        elif env == 'test4':
            base_url = "https://gw-tch.test4.xiaoluxue.cn/teacher-api"
        elif env == 'prod':
            base_url = "https://gw-tch.xiaoluxue.com/teacher-api"
        # 禁用SSL验证以避免证书问题
        super().__init__(base_url, headers, verify_ssl=False)

    
    
    # ==================== 基础信息接口 ====================
    
    @api_method()
    def get_teacher_detail(self, **kwargs) -> requests.Response:
        """
        通过token获取教师的学校、职务、班级
        
        Returns:
            requests.Response: 响应对象，包含教师信息、职务信息、学校信息等
        """
        url = '/api/v1/teacher/detail'

        return self.client.get(url)
    
    @api_method()
    def get_class_students(self, class_ids: Optional[str] = None, **kwargs) -> requests.Response:
        """
        获取班级下的学生信息
        
        Args:
            class_ids: 班级ID，多个值以逗号分隔，如 "3,4,6"
            
        Returns:
            requests.Response: 响应对象，包含班级学生列表
        """
        url = '/api/v1/teacher/class/students'
        params = {}
        if class_ids:
            params['classIDs'] = class_ids
        return self.client.get(url, params=params)
    
    # ==================== 课程表管理接口 ====================
    
    @api_method()
    def store_schedule_direct(self, teacher_id: int, school_id: int, date: str, **kwargs) -> requests.Response:
        """
        课程表数据存储
        
        Args:
            teacher_id: 教师ID
            school_id: 学校ID
            date: 日期，格式：YYYY-MM-DD
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/schedule/store/direct'
        data = {
            "teacherId": teacher_id,
            "schoolId": school_id,
            "date": date
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def check_is_teaching(self, teacher_id: int, school_id: int, **kwargs) -> requests.Response:
        """
        检测是否上课
        
        Args:
            teacher_id: 教师ID
            school_id: 学校ID
            
        Returns:
            requests.Response: 响应对象，包含是否在上课的状态
        """
        url = '/api/v1/schedule/is_teaching'
        params = {
            "teacher_id": teacher_id,
            "school_id": school_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_teaching_status(self, teacher_id: int, school_id: int, date: str, time: str, 
                            school_year_id: int = 0, weekday: Optional[int] = None, **kwargs) -> requests.Response:
        """
        检查指定教师在特定时间点是否在上课
        
        teacher_id：教师ID（必填）
        school_id：学校ID（必填）
        school_year_id：学年ID（可选，默认为0）
        start_date：开始日期（可选，默认为当前日期）
        end_date：结束日期（可选，默认为当前日期）
        date：要检查的日期（可选，默认为当前日期，格式：YYYY-MM-DD）
        time：要检查的时间（可选，默认为当前时间，格式：HH:MM:SS）
        weekday：星期几（可选，1-7表示周一到周日，默认根据date参数计算）
        
        Args:
            teacher_id: 教师ID（必填）
            school_id: 学校ID（必填）
            date: 要检查的日期（格式：YYYY-MM-DD）
            time: 要检查的时间（格式：HH:MM:SS）
            school_year_id: 学年ID（可选，默认为0）
            weekday: 星期几（可选，1-7表示周一到周日）
            
        Returns:
            requests.Response: 响应对象，包含教师是否在上课的状态
        """
        url = '/internal/api/v1/teaching_status'
        params = {
            "teacher_id": teacher_id,
            "school_id": school_id,
            "date": date,
            "time": time
        }
        if school_year_id:
            params["school_year_id"] = school_year_id
        if weekday:
            params["weekday"] = weekday
        return self.client.get(url, params=params)
    
    @api_method()
    def get_redis_teachers(self, **kwargs) -> requests.Response:
        """
        获取redis学校老师列表
        
        Returns:
            requests.Response: 响应对象，包含教师列表
        """
        url = '/internal/api/v1/teachers'
        return self.client.get(url)
    
    @api_method()
    def store_schedule_auth(self, teacher_id: int, school_id: int, school_year_id: int,
                            start_date: str, end_date: str, **kwargs) -> requests.Response:
        """
        通过接口获取课程表存储到redis
        
        ### 返回参数说明
        | 参数名 | 类型 | 必含 | 说明 |
        | --- | --- | --- | --- |
        | code | int | 是 | 状态码 |
        | message | string | 是 | 状态描述 |
        | data | object | 是 | 响应数据 |
        | » classroomId | uint64 | 是 | 课堂ID |
        | » queryTime | int64 | 是 | 查询时间(UTC秒数) |
        | » students | array | 是 | 学生学习分列表 |
        | »» studentId | uint64 | 是 | 学生ID |
        | »» studentName | string | 是 | 学生姓名 |
        | »» avatarUrl | string | 是 | 头像URL |
        | »» learningScore | int64 | 是 | 学习分数 |
        | »» learningTime | uint64 | 是 | 学习时长(秒) |
        | »» correctCount | uint64 | 是 | 正确答题数 |
        | »» totalCount | uint64 | 是 | 总答题数 |
        
        Args:
            teacher_id: 教师ID
            school_id: 学校ID
            school_year_id: 学年ID
            start_date: 开始日期（格式：YYYY-MM-DD）
            end_date: 结束日期（格式：YYYY-MM-DD）
            
        Returns:
            requests.Response: 响应对象，包含课程表数据
        """
        url = '/api/v1/schedule/store/auth'
        params = {
            "teacher_id": teacher_id,
            "school_id": school_id,
            "school_year_id": school_year_id,
            "start_date": start_date,
            "end_date": end_date
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_week_schedule(self, teacher_id: int, school_id: int, school_year_id: int,
                          start_date: str, end_date: str, **kwargs) -> requests.Response:
        """
        从运营中心获取的教师课程表
        
        Args:
            teacher_id: 教师ID
            school_id: 学校ID
            school_year_id: 学年ID
            start_date: 开始日期（格式：YYYY-MM-DD）
            end_date: 结束日期（格式：YYYY-MM-DD）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/internal/api/v1/teacher/weekSchedule'
        params = {
            "teacher_id": teacher_id,
            "school_id": school_id,
            "school_year_id": school_year_id,
            "start_date": start_date,
            "end_date": end_date
        }
        return self.client.get(url, params=params)
    
    # ==================== 学生行为管理接口 ====================
    
    @api_method()
    def send_student_evaluate(self, teacher_id: int, student_id: int, content: str,
                              evaluate_type: str, classroom_id: int, school_id: Optional[int] = None,
                              class_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        发送评价
        
        Args:
            teacher_id: 教师ID
            student_id: 学生ID
            content: 评价内容
            evaluate_type: 评价类型
            classroom_id: 课堂ID
            school_id: 学校ID
            class_id: 班级ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/student/evaluate'
        data = {
            "teacherId": teacher_id,
            "studentId": student_id,
            "content": content,
            "evaluateType": evaluate_type,
            "classroomId": classroom_id
        }
        if school_id:
            data["schoolId"] = school_id
        if class_id:
            data["classId"] = class_id
        return self.client.post(url, json=data)
    
    @api_method()
    def get_classroom_learning_scores(self, classroom_id: int, **kwargs) -> requests.Response:
        """
        课堂学习分排行
        
        ## 响应参数
        | 参数名 | 类型 | 必填 | 说明 |
        |-------|------|------|------|
        | studentId | int64 | 是 | 学生ID，唯一标识，例如：104 |
        | studentName | string | 是 | 学生姓名，例如："张斐斐" |
        | avatarUrl | string | 是 | 学生头像URL地址，例如："https://via.placeholder.com/100" |
        | learningScore | int | 是 | 学习得分，范围0-10分，反映学生的整体学习表现，例如：7分 |
        | learningTime | int64 | 是 | 学习时长，单位：秒。例如：450秒 = 7.5分钟 |
        | correctCount | int | 是 | 答对题目数量，例如：0 |
        | totalCount | int | 是 | 总题目数量，例如：0 |
        
        Args:
            classroom_id: 课堂ID
            
        Returns:
            requests.Response: 响应对象，包含学生学习分排行数据
        """
        url = '/api/v1/behavior/classroom/learning-scores'
        params = {
            "classroomId": classroom_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_class_latest_behaviors(self, classroom_id: int, **kwargs) -> requests.Response:
        """
        获取班级学生最新行为
        获取班级学生的最新学习行为，包括浏览、答题、提问等行为类型
        
        Args:
            classroom_id: 课堂ID
            
        Returns:
            requests.Response: 响应对象，包含学生最新行为数据
        """
        url = '/api/v1/behavior/class/latest-behaviors'
        params = {
            "classroomId": classroom_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def send_attention(self, classroom_id: int, student_ids: List[int], 
                       teacher_id: Optional[int] = None, teacher_name: Optional[str] = None, 
                       attention_message: Optional[str] = None, **kwargs) -> requests.Response:
        """
        提醒学生接口
        
        Args:
            classroom_id: 课堂ID
            student_ids: 学生ID列表
            teacher_id: 教师ID
            teacher_name: 教师姓名
            attention_message: 提醒消息
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/attention'
        data = {
            "classroomID": classroom_id,
            "studentIDs": student_ids
        }
        if teacher_id:
            data["teacherID"] = teacher_id
        if teacher_name:
            data["teacherName"] = teacher_name
        if attention_message:
            data["attentionMessage"] = attention_message
        return self.client.post(url, json=data)
    
    @api_method()
    def send_praise(self, classroom_id: int, student_ids: List[int], 
                    praise_type: Optional[str] = None, **kwargs) -> requests.Response:
        """
        表扬学生接口
        
        Args:
            classroom_id: 课堂ID
            student_ids: 学生ID列表
            praise_type: 表扬类型
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/praise'
        data = {
            "classroomID": classroom_id,
            "studentIDs": student_ids
        }
        if praise_type:
            data["praiseType"] = praise_type
        return self.client.post(url, json=data)
    
    # ==================== 学科小组管理接口 ====================
    
    @api_method()
    def create_subject_group(self, subject_id: int, classes: List[Dict], **kwargs) -> requests.Response:
        """
        创建学科小组
        支持批量创建多个班级的学科小组
        
        Args:
            subject_id: 学科ID
            classes: 班级列表，每个元素包含 classId, groupName, studentIds
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/create'
        data = {
            "subjectId": subject_id,
            "class": classes
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_subject_group_list(self, subject_id: int, class_id: Optional[int] = None, 
                               page: int = 1, page_size: int = 10, 
                               keyword: Optional[str] = None, **kwargs) -> requests.Response:
        """
        获取学科小组列表
        
        Args:
            subject_id: 科目ID
            class_id: 班级ID（可选）
            page: 页码（默认1）
            page_size: 每页数量（默认10）
            keyword: 组名模糊查询关键词
            
        Returns:
            requests.Response: 响应对象，包含学科小组列表
        """
        url = '/list'
        params: Dict[str, Union[int, str]] = {
            "subjectId": subject_id,
            "page": page,
            "pageSize": page_size
        }
        if class_id:
            params["classId"] = class_id
        if keyword:
            params["keyword"] = keyword
        return self.client.get(url, params=params)
    
    @api_method()
    def update_subject_group(self, group_id: int, group_name: Optional[str] = None,
                             student_ids: Optional[List[int]] = None, remark: Optional[str] = None, 
                             **kwargs) -> requests.Response:
        """
        更新学科小组
        
        Args:
            group_id: 小组编号
            group_name: 小组名称（可选）
            student_ids: 学生编号数组（可选）
            remark: 说明（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/update'
        data: Dict[str, Union[int, str, List[int]]] = {
            "groupId": group_id
        }
        if group_name:
            data["groupName"] = group_name
        if student_ids:
            data["studentIds"] = student_ids
        if remark:
            data["remark"] = remark
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_subject_groups(self, group_ids: List[int], **kwargs) -> requests.Response:
        """
        删除学科小组
        
        Args:
            group_ids: 小组编号数组
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/delete'
        data = {
            "groupIds": group_ids
        }
        return self.client.delete(url, json=data)
    
    @api_method()
    def get_class_groups(self, class_ids: str, subject_id: int, **kwargs) -> requests.Response:
        """
        获取班级学科小组（Top 8）
        
        Args:
            class_ids: 班级编号字符串分割，如 "43,44,45"
            subject_id: 科目编号
            
        Returns:
            requests.Response: 响应对象，包含班级学科小组信息
        """
        url = '/class-groups'
        params = {
            "classIds": class_ids,
            "subjectId": subject_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def add_students_to_group(self, group_id: int, student_ids: List[int], **kwargs) -> requests.Response:
        """
        添加学生到小组
        
        Args:
            group_id: 小组编号
            student_ids: 学生编号ID数组
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/add-students'
        data = {
            "groupId": group_id,
            "studentIds": student_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def remove_students_from_group(self, group_id: int, student_ids: List[int], **kwargs) -> requests.Response:
        """
        从小组移除学生
        
        Args:
            group_id: 小组编号
            student_ids: 学生编号ID数组
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/remove-students'
        data = {
            "groupId": group_id,
            "studentIds": student_ids
        }
        return self.client.post(url, json=data)
    
    # ==================== 任务管理接口 ====================
    
    @api_method()
    def create_task(self, subject: int, task_type: int, task_name: str, 
                   resources: List[Dict], student_groups: List[Dict],
                   teacher_comment: Optional[str] = None, task_extra_info: Optional[str] = None,
                   biz_tree_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        创建任务
        
        Args:
            subject: 学科枚举
            task_type: 任务类型：10课程，20作业，30测验，40资源
            task_name: 任务名称
            resources: 任务资源列表，每个元素包含 resourceId 和 resourceType
            student_groups: 学生群组列表
            teacher_comment: 老师留言（可选）
            task_extra_info: 任务的额外信息，前端自己使用（可选）
            biz_tree_id: 业务树ID，创建课程任务时传递（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/create'
        data = {
            "subject": subject,
            "taskType": task_type,
            "taskName": task_name,
            "resources": resources,
            "studentGroups": student_groups
        }
        if teacher_comment:
            data["teacherComment"] = teacher_comment
        if task_extra_info:
            data["taskExtraInfo"] = task_extra_info
        if biz_tree_id:
            data["bizTreeId"] = biz_tree_id
        return self.client.post(url, json=data)
    
    @api_method()
    def update_task(self, task_id: int, task_name: Optional[str] = None, **kwargs) -> requests.Response:
        """
        更新任务
        
        Args:
            task_id: 任务ID
            task_name: 任务名称（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/update'
        data: Dict[str, Union[int, str]] = {
            "taskId": task_id
        }
        if task_name:
            data["taskName"] = task_name
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_tasks(self, task_ids: List[int], **kwargs) -> requests.Response:
        """
        删除任务
        
        Args:
            task_ids: 任务ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/delete'
        data = {
            "taskIds": task_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def update_task_assign(self, assign_id: int, start_time: Optional[int] = None, 
                          deadline: Optional[int] = None, **kwargs) -> requests.Response:
        """
        更新任务分配
        
        Args:
            assign_id: 任务分配ID
            start_time: 开始时间（UTC秒数）（可选）
            deadline: 截止时间（UTC秒数）（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/assign/update'
        data = {
            "assignId": assign_id
        }
        if start_time:
            data["startTime"] = start_time
        if deadline:
            data["deadline"] = deadline
        return self.client.post(url, json=data)
    
    # ==================== 消息管理接口 ====================
    
    @api_method()
    def send_message(self, task_id: int, assign_id: int, students: List[Dict], **kwargs) -> requests.Response:
        """
        发送消息
        
        Args:
            task_id: 任务ID
            assign_id: 分配ID
            students: 学生列表，每个元素包含学生消息信息
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/message/send'
        data = {
            "taskId": task_id,
            "assignId": assign_id,
            "students": students
        }
        return self.client.post(url, json=data)
    
    # ==================== 学生选择器接口 ====================
    
    @api_method()
    def get_selected_students(self, student_ids: List[int], class_ids: Optional[List[int]] = None,
                             group_ids: Optional[List[int]] = None, **kwargs) -> requests.Response:
        """
        获取已选择的学生列表
        
        Args:
            student_ids: 自定义学生ID列表
            class_ids: 班级ID列表（可选）
            group_ids: 小组ID列表（可选）
            
        Returns:
            requests.Response: 响应对象，包含已选择的学生信息
        """
        url = '/api/v1/student/selector/selected'
        data = {
            "studentIds": student_ids
        }
        if class_ids:
            data["classIds"] = class_ids
        if group_ids:
            data["groupIds"] = group_ids
        return self.client.post(url, json=data)
    
    @api_method()
    def get_selector_students(self, **kwargs) -> requests.Response:
        """
        获取学生选择器数据
        获取教师可选择的所有学生数据，包括班级和小组信息
        
        Returns:
            requests.Response: 响应对象，包含学生选择器数据
        """
        url = '/api/v1/student/selector/list'
        return self.client.get(url)
    
    # ==================== 学生分组管理接口 ====================
    
    @api_method()
    def get_group_students(self, group_ids: List[int], **kwargs) -> requests.Response:
        """
        获取学科小组学生
        根据小组ID列表获取所有学生信息（去重）
        
        Args:
            group_ids: 小组ID列表
            
        Returns:
            requests.Response: 响应对象，包含小组学生信息
        """
        url = '/api/v1/student/groups'
        params = {
            "groupIds": ",".join(map(str, group_ids))
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def batch_select_students(self, subject_id: int, batch_type: str,
                             selected_student_ids: Optional[List[int]] = None,
                             class_ids: Optional[List[int]] = None,
                             group_ids: Optional[List[int]] = None, **kwargs) -> requests.Response:
        """
        批量选择学生
        支持全选和反选操作
        
        Args:
            subject_id: 学科ID
            batch_type: 批量类型（"all"全选，"reverse"反选）
            selected_student_ids: 已选择的学生ID列表（反选时使用）
            class_ids: 班级ID列表（可选）
            group_ids: 小组ID列表（可选）
            
        Returns:
            requests.Response: 响应对象，包含批量选择后的学生信息
        """
        url = '/api/v1/student/batch-select'
        data = {
            "subjectId": subject_id,
            "batchType": batch_type
        }
        if selected_student_ids:
            data["selectedStudentIds"] = selected_student_ids
        if class_ids:
            data["classIds"] = class_ids
        if group_ids:
            data["groupIds"] = group_ids
        return self.client.post(url, json=data)
    
    @api_method()
    def batch_group_students(self, subject_id: int, students: List[Dict],
                            group_size: int = 4, group_method: str = "random", **kwargs) -> requests.Response:
        """
        批量分组学生
        将学生按指定规则分成若干小组
        
        Args:
            subject_id: 学科ID
            students: 学生列表，每个元素包含 studentId, studentName 等
            group_size: 每组人数（默认4人）
            group_method: 分组方式（"random"随机，"sequential"顺序）
            
        Returns:
            requests.Response: 响应对象，包含分组结果
        """
        url = '/api/v1/student/batch-group'
        data = {
            "subjectId": subject_id,
            "students": students,
            "groupSize": group_size,
            "groupMethod": group_method
        }
        return self.client.post(url, json=data)
    
    # ==================== 资源管理接口 ====================
    
    @api_method()
    def get_temp_selections(self, subject: int, **kwargs) -> requests.Response:
        """
        获取临时选择资源
        
        Args:
            subject: 学科ID
            
        Returns:
            requests.Response: 响应对象，包含临时选择的资源列表
        """
        url = '/api/v1/resource/temp-selection'
        params = {
            "subject": subject
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def create_temp_selection(self, subject: int, resource_id: str, resource_type: int, **kwargs) -> requests.Response:
        """
        创建临时选择资源
        
        Args:
            subject: 学科ID
            resource_id: 资源ID
            resource_type: 资源类型：100其它资源，101AI课，102巩固练习，103试题，104试卷
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/temp-selection'
        data = {
            "subject": subject,
            "resourceId": resource_id,
            "resourceType": resource_type
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_temp_selections(self, subject: int, question_ids: List[str], **kwargs) -> requests.Response:
        """
        删除临时选择资源
        
        Args:
            subject: 学科ID
            question_ids: 要删除的记录ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/temp-selection'
        data = {
            "subject": subject,
            "questionIds": question_ids
        }
        return self.client.delete(url, json=data)
    
    @api_method()
    def get_favorites(self, subject: Optional[int] = None, page: int = 1, page_size: int = 20, **kwargs) -> requests.Response:
        """
        获取收藏资源
        
        Args:
            subject: 学科ID（可选）
            page: 页码（默认1）
            page_size: 每页数量（默认20）
            
        Returns:
            requests.Response: 响应对象，包含收藏资源列表
        """
        url = '/api/v1/resource/favorites'
        params = {
            "page": page,
            "pageSize": page_size
        }
        if subject:
            params["subject"] = subject
        return self.client.get(url, params=params)
    
    @api_method()
    def create_favorite(self, resource_id: str, resource_type: Optional[int] = None, **kwargs) -> requests.Response:
        """
        创建收藏
        
        Args:
            resource_id: 资源ID
            resource_type: 资源类型（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/favorites'
        data: Dict[str, Union[str, int]] = {
            "resourceId": resource_id
        }
        if resource_type:
            data["resourceType"] = resource_type
        return self.client.post(url, json=data)
    
    @api_method()
    def cancel_favorite(self, resource_id: str, **kwargs) -> requests.Response:
        """
        取消收藏
        
        Args:
            resource_id: 资源ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/favorites'
        data = {
            "resourceId": resource_id
        }
        return self.client.delete(url, json=data)
    
    @api_method()
    def create_favorite_workflow(self, resource_id: str, resource_type: Optional[int] = None, **kwargs) -> requests.Response:
        """
        创建收藏（工作流）
        
        Args:
            resource_id: 资源ID
            resource_type: 资源类型（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/favorites/workflow'
        data: Dict[str, Union[str, int]] = {
            "resourceId": resource_id
        }
        if resource_type:
            data["resourceType"] = resource_type
        return self.client.post(url, json=data)
    
    @api_method()
    def cancel_favorite_workflow(self, resource_id: str, **kwargs) -> requests.Response:
        """
        取消收藏（工作流）
        
        Args:
            resource_id: 资源ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/favorites/workflow'
        data = {
            "resourceId": resource_id
        }
        return self.client.delete(url, json=data)
    
    # ==================== 反馈管理接口 ====================
    
    @api_method()
    def get_feedback_types(self, **kwargs) -> requests.Response:
        """
        获取反馈类型列表
        
        Returns:
            requests.Response: 响应对象，包含反馈类型列表
        """
        url = '/api/v1/feedback/types'
        return self.client.get(url)
    
    @api_method()
    def submit_feedback(self, feedback_type: int, content: str,
                       contact_info: Optional[str] = None,
                       attachments: Optional[List[str]] = None, **kwargs) -> requests.Response:
        """
        提交反馈
        
        Args:
            feedback_type: 反馈类型ID
            content: 反馈内容
            contact_info: 联系方式（可选）
            attachments: 附件URL列表（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/feedback/submit'
        data = {
            "feedbackType": feedback_type,
            "content": content
        }
        if contact_info:
            data["contactInfo"] = contact_info
        if attachments:
            data["attachments"] = attachments
        return self.client.post(url, json=data)
    
    # ==================== 学生详情接口 ====================
    
    @api_method()
    def get_student_detail(self, student_id: int, **kwargs) -> requests.Response:
        """
        获取学生详细信息
        
        Args:
            student_id: 学生ID
            
        Returns:
            requests.Response: 响应对象，包含学生详细信息
        """
        url = f'/api/v1/student/{student_id}/detail'
        return self.client.get(url)
    
    @api_method()
    def get_student_reports(self, student_id: int, report_type: str = "all",
                           start_date: Optional[str] = None, end_date: Optional[str] = None,
                           **kwargs) -> requests.Response:
        """
        获取学生报告
        
        Args:
            student_id: 学生ID
            report_type: 报告类型（默认"all"）
            start_date: 开始日期（可选，格式：YYYY-MM-DD）
            end_date: 结束日期（可选，格式：YYYY-MM-DD）
            
        Returns:
            requests.Response: 响应对象，包含学生报告数据
        """
        url = f'/api/v1/student/{student_id}/reports'
        params = {
            "reportType": report_type
        }
        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        return self.client.get(url, params=params)
    
    # ==================== 临时选择接口 ====================
    
    @api_method()
    def create_temp_selection_v2(self, subject: int, resource_id: str, resource_type: int, **kwargs) -> requests.Response:
        """
        创建教师临时选择
        
        Args:
            subject: 学科
            resource_id: 资源ID
            resource_type: 资源类型：100其它资源，101AI课，102巩固练习，103试题，104试卷
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/temp-selection/create'
        data = {
            "subject": subject,
            "resourceId": resource_id,
            "resourceType": resource_type
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_temp_selection_v2(self, subject: int, question_ids: List[str], **kwargs) -> requests.Response:
        """
        删除教师临时选择
        
        Args:
            subject: 学科
            question_ids: 要删除的记录ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/temp-selection/delete'
        data = {
            "subject": subject,
            "questionIds": question_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_temp_selection_list_v2(self, subject: int, **kwargs) -> requests.Response:
        """
        查询教师临时选择列表
        
        Args:
            subject: 学科
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/temp-selection/list'
        params = {
            "subject": subject
        }
        return self.client.get(url, params=params)
    
    # ==================== 行为管理接口 ====================
    
    @api_method()
    def report_teacher_behavior(self, school_id: int, class_id: int, teacher_id: int, 
                               behavior_type: str, context: str, classroom_id: Optional[int] = None,
                               communication_session_id: Optional[str] = None, **kwargs) -> requests.Response:
        """
        教师行为上报
        
        Args:
            school_id: 学校ID
            class_id: 班级ID
            teacher_id: 教师ID
            behavior_type: 行为类型
            context: 上下文
            classroom_id: 课堂ID（可选）
            communication_session_id: 会话ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/teacher'
        data = {
            "school_id": school_id,
            "class_id": class_id,
            "teacher_id": teacher_id,
            "behavior_type": behavior_type,
            "context": context
        }
        if classroom_id:
            data["classroom_id"] = classroom_id
        if communication_session_id:
            data["communication_session_id"] = communication_session_id
        return self.client.post(url, json=data)
    
    @api_method()
    def open_session(self, school_id: int, user_id: int, user_type: str, session_type: str,
                    course_id: int, target_type: str, classroom_id: Optional[int] = None,
                    target_id: Optional[str] = None, **kwargs) -> requests.Response:
        """
        创建会话
        
        Args:
            school_id: 学校ID
            user_id: 用户ID
            user_type: 用户类型
            session_type: 会话类型
            course_id: 学科ID
            target_type: 目标类型
            classroom_id: 课堂ID（可选）
            target_id: 目标ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/session/open'
        data = {
            "school_id": school_id,
            "user_id": user_id,
            "user_type": user_type,
            "session_type": session_type,
            "course_id": course_id,
            "target_type": target_type
        }
        if classroom_id:
            data["classroom_id"] = classroom_id
        if target_id:
            data["target_id"] = target_id
        return self.client.post(url, json=data)
    
    @api_method()
    def close_session(self, school_id: int, user_id: int, user_type: str, session_id: str, **kwargs) -> requests.Response:
        """
        关闭会话
        
        Args:
            school_id: 学校ID
            user_id: 用户ID
            user_type: 用户类型
            session_id: 会话ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/session/close'
        data = {
            "school_id": school_id,
            "user_id": user_id,
            "user_type": user_type,
            "session_id": session_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def submit_session_message(self, school_id: int, session_id: str, user_id: int,
                              user_type: str, message_type: str, message_content: Optional[str] = None,
                              answer_to: Optional[str] = None, **kwargs) -> requests.Response:
        """
        提交会话记录
        
        Args:
            school_id: 学校ID
            session_id: 会话ID
            user_id: 用户ID
            user_type: 用户类型
            message_type: 消息类型
            message_content: 消息内容（可选）
            answer_to: 回复的消息ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/session/message'
        data = {
            "school_id": school_id,
            "session_id": session_id,
            "user_id": user_id,
            "user_type": user_type,
            "message_type": message_type
        }
        if message_content:
            data["message_content"] = message_content
        if answer_to:
            data["answer_to"] = answer_to
        return self.client.post(url, json=data)
    
    @api_method()
    def get_session_messages(self, session_id: str, **kwargs) -> requests.Response:
        """
        查询指定会话的全部消息
        
        Args:
            session_id: 会话UUID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/session/messages'
        params = {
            "session_id": session_id
        }
        return self.client.get(url, params=params)

    # ==================== 原有方法保留 ====================
    
    @api_method()
    def get_answer_panel(self,
                         keyword: str = "",
                         all_questions: bool = True,
                         sort_by: str = "answerCount",
                         sort_type: str = "desc",
                         page: int = 1,
                         page_size: int = 100,
                         assign_id: int = 280,
                         task_id: int = 227,
                         title_key: str = "",
                         **kwargs) -> requests.Response:
        """
        获取答题面板数据
        
        Args:
            keyword: 关键词
            all_questions: 是否包含所有问题
            sort_by: 排序字段
            sort_type: 排序类型
            page: 页码
            page_size: 每页大小
            assign_id: 作业ID
            task_id: 任务ID
            title_key: 标题关键词
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/answer-panel'
        
        params = {
            "keyword": keyword,
            "allQuestions": str(all_questions).lower(),
            "sortBy": sort_by,
            "sortType": sort_type,
            "page": page,
            "pageSize": page_size,
            "assignId": assign_id,
            "taskId": task_id,
            "titleKey": title_key
        }
        
        return self.client.get(url, params=params)
    
    # ==================== 学习统计接口 ====================
    
    @api_method()
    def get_student_classroom_detail(self, classroom_id: str, student_id: str, **kwargs) -> requests.Response:
        """
        学习中心获取学生课堂详情
        
        Args:
            classroom_id: 课堂ID
            student_id: 学生ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/internal/learning-statistics/student-classroom-detail'
        params = {
            "classroomId": classroom_id,
            "studentId": student_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_student_behavior_summary(self, classroom_id: List[str], student_id: str, **kwargs) -> requests.Response:
        """
        学习中心获取课堂summary接口
        
        Args:
            classroom_id: 课堂ID列表
            student_id: 学生ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/internal/learning-statistics/student-behavior-summary'
        params = {
            "classroomId": classroom_id,
            "studentId": student_id
        }
        return self.client.get(url, params=params)
    
    # ==================== 任务报告接口 ====================
    
    @api_method()
    def get_task_report_answers(self, task_id: int, assign_id: int, resource_id: Optional[str] = None,
                                resource_type: Optional[int] = None, question_type: Optional[int] = None,
                                title_key: Optional[str] = None, all_questions: Optional[bool] = None,
                                sort_by: Optional[str] = None, sort_type: Optional[str] = None,
                                page: int = 1, page_size: int = 10, **kwargs) -> requests.Response:
        """
        班级或小组答题结果
        
        Args:
            task_id: 任务ID
            assign_id: 任务布置ID
            resource_id: 资源ID（可选）
            resource_type: 资源类型（可选）
            question_type: 题型（可选）
            title_key: 题目关键词（可选）
            all_questions: 是否查看全部题目（可选）
            sort_by: 排序key（可选）
            sort_type: 排序方式（可选）
            page: 页码
            page_size: 分页大小
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/answers'
        params: Dict[str, Any] = {
            "taskId": task_id,
            "assignId": assign_id,
            "page": page,
            "pageSize": page_size
        }
        if resource_id:
            params["resourceId"] = resource_id
        if resource_type:
            params["resourceType"] = resource_type
        if question_type is not None:
            params["questionType"] = question_type
        if title_key:
            params["titleKey"] = title_key
        if all_questions is not None:
            params["allQuestions"] = all_questions
        if sort_by:
            params["sortBy"] = sort_by
        if sort_type:
            params["sortType"] = sort_type
        return self.client.get(url, params=params)
    
    @api_method()
    def get_class_task_avg_accuracy_and_progress(self, task_id: str, assign_id: str, **kwargs) -> requests.Response:
        """
        教师任务报告列表
        
        Args:
            task_id: 任务ID
            assign_id: 任务布置ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/getClassTaskAvgAccuracyAndAvgProgress'
        params = {
            "taskId": task_id,
            "assignId": assign_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_task_detail_info(self, task_id: str, assign_id: str, **kwargs) -> requests.Response:
        """
        获取任务详情头部基本信息
        
        Args:
            task_id: 任务ID
            assign_id: 任务布置ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/detail'
        params = {
            "taskId": task_id,
            "assignId": assign_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def send_task_message_to_students(self, task_id: int, assign_id: int, students: List[Dict], **kwargs) -> requests.Response:
        """
        发送消息给学生
        
        Args:
            task_id: 任务ID
            assign_id: 分配ID
            students: 学生列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/message/send'
        data = {
            "taskId": task_id,
            "assignId": assign_id,
            "students": students
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_task_report_list_v2(self, page: int = 1, page_size: int = 10, keyword: Optional[str] = None,
                            start_date: Optional[str] = None, end_date: Optional[str] = None,
                            task_type: Optional[int] = None, group_type: Optional[int] = None,
                            group_id: Optional[int] = None, subject: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取报告列表
        
        Args:
            page: 页码
            page_size: 每页数量
            keyword: 检索关键字（可选）
            start_date: 任务查询范围开始日期（可选）
            end_date: 任务查询范围截止日期（可选）
            task_type: 任务类型（可选）
            group_type: 群组类型（可选）
            group_id: 查询对象ID（可选）
            subject: 学科ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/list'
        params: Dict[str, Any] = {
            "page": page,
            "pageSize": page_size
        }
        if keyword:
            params["keyword"] = keyword
        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        if task_type is not None:
            params["taskType"] = task_type
        if group_type is not None:
            params["groupType"] = group_type
        if group_id:
            params["groupId"] = group_id
        if subject:
            params["subject"] = subject
        return self.client.get(url, params=params)
    
    @api_method()
    def get_task_report_detail_v2(self, task_id: int, assign_id: int, resource_id: Optional[str] = None,
                              resource_type: Optional[int] = None, student_name: Optional[str] = None,
                              page: int = 1, page_size: int = 10, sort_by: Optional[str] = None,
                              sort_type: Optional[str] = None, **kwargs) -> requests.Response:
        """
        获取任务布置对象报告详情
        
        Args:
            task_id: 任务ID
            assign_id: 任务布置ID
            resource_id: 资源ID（可选）
            resource_type: 资源类型（可选）
            student_name: 学生姓名（可选）
            page: 页码
            page_size: 分页大小
            sort_by: 排序key（可选）
            sort_type: 排序方式（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/detail'
        params: Dict[str, Any] = {
            "taskId": task_id,
            "assignId": assign_id,
            "page": page,
            "pageSize": page_size
        }
        if resource_id:
            params["resourceId"] = resource_id
        if resource_type:
            params["resourceType"] = resource_type
        if student_name:
            params["studentName"] = student_name
        if sort_by:
            params["sortBy"] = sort_by
        if sort_type:
            params["sortType"] = sort_type
        return self.client.get(url, params=params)
    
    @api_method()
    def export_task_report_csv(self, task_id: int, assign_id: int, resource_id: Optional[str] = None,
                          resource_type: Optional[int] = None, fields: Optional[str] = None,
                          sort_by: Optional[str] = None, sort_type: Optional[str] = None, **kwargs) -> requests.Response:
        """
        导出任务布置对象报告
        
        Args:
            task_id: 任务ID
            assign_id: 任务布置ID
            resource_id: 资源ID（可选）
            resource_type: 资源类型（可选）
            fields: 要导出的字段（可选）
            sort_by: 排序key（可选）
            sort_type: 排序方式（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/export'
        params: Dict[str, Any] = {
            "taskId": task_id,
            "assignId": assign_id
        }
        if resource_id:
            params["resourceId"] = resource_id
        if resource_type:
            params["resourceType"] = resource_type
        if fields:
            params["fields"] = fields
        if sort_by:
            params["sortBy"] = sort_by
        if sort_type:
            params["sortType"] = sort_type
        return self.client.get(url, params=params)

    
    @api_method()
    def get_student_task_answers_v2(self, task_id: int, assign_id: int, student_id: int,
                                resource_id: Optional[str] = None, resource_type: Optional[int] = None,
                                question_type: Optional[int] = None, title_key: Optional[str] = None,
                                all_questions: Optional[bool] = None, sort_by: Optional[str] = None,
                                sort_type: Optional[str] = None, page: int = 1, page_size: int = 10,
                                **kwargs) -> requests.Response:
        """
        学生单次任务全部答题结果
        
        Args:
            task_id: 任务ID
            assign_id: 任务布置ID
            student_id: 学生ID
            resource_id: 资源ID（可选）
            resource_type: 资源类型（可选）
            question_type: 题型（可选）
            title_key: 题目关键词（可选）
            all_questions: 是否查看全部题目（可选）
            sort_by: 排序key（可选）
            sort_type: 排序方式（可选）
            page: 页码
            page_size: 分页大小
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/student/answers'
        params: Dict[str, Any] = {
            "taskId": task_id,
            "assignId": assign_id,
            "studentId": student_id,
            "page": page,
            "pageSize": page_size
        }
        if resource_id:
            params["resourceId"] = resource_id
        if resource_type:
            params["resourceType"] = resource_type
        if question_type is not None:
            params["questionType"] = question_type
        if title_key:
            params["titleKey"] = title_key
        if all_questions is not None:
            params["allQuestions"] = all_questions
        if sort_by:
            params["sortBy"] = sort_by
        if sort_type:
            params["sortType"] = sort_type
        return self.client.get(url, params=params)
    
    @api_method()
    def get_latest_tasks_report(self, subject: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取最近布置的任务
        
        Args:
            subject: 学科ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/latest'
        params = {}
        if subject:
            params["subject"] = subject
        return self.client.get(url, params=params)
    
    @api_method()
    def get_answer_panel_v2(self, task_id: int, assign_id: int, resource_id: Optional[str] = None,
                        resource_type: Optional[int] = None, question_type: Optional[int] = None,
                        keyword: Optional[str] = None, all_questions: Optional[bool] = None,
                        sort_by: Optional[str] = None, sort_type: Optional[str] = None,
                        page: int = 1, page_size: int = 10, **kwargs) -> requests.Response:
        """
        题目面板（指定任务对象每个题目的正确率）
        
        Args:
            task_id: 任务ID
            assign_id: 任务布置ID
            resource_id: 资源ID（可选）
            resource_type: 资源类型（可选）
            question_type: 题型（可选）
            keyword: 题目关键词（可选）
            all_questions: 是否查看全部题目（可选）
            sort_by: 排序key（可选）
            sort_type: 排序方式（可选）
            page: 页码
            page_size: 分页大小
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/answer-panel'
        params: Dict[str, Any] = {
            "taskId": task_id,
            "assignId": assign_id,
            "page": page,
            "pageSize": page_size
        }
        if resource_id:
            params["resourceId"] = resource_id
        if resource_type:
            params["resourceType"] = resource_type
        if question_type is not None:
            params["questionType"] = question_type
        if keyword:
            params["keyword"] = keyword
        if all_questions is not None:
            params["allQuestions"] = all_questions
        if sort_by:
            params["sortBy"] = sort_by
        if sort_type:
            params["sortType"] = sort_type
        return self.client.get(url, params=params)
    
    @api_method()
    def get_task_report_setting_v2(self, class_id: int, subject: int, **kwargs) -> requests.Response:
        """
        获取任务报告设置（班级+科目）
        
        Args:
            class_id: 班级ID
            subject: 学科ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/setting'
        params = {
            "classId": class_id,
            "subject": subject
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_suggestion_template_v2(self, **kwargs) -> requests.Response:
        """
        获取线下沟通的参考模板（已废弃）
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/suggestion-template'
        return self.client.get(url)
    
    @api_method()
    def update_task_report_setting_v2(self, class_id: int, subject: int, report_setting: Dict, **kwargs) -> requests.Response:
        """
        更新任务报告设置（班级+科目）
        
        Args:
            class_id: 班级ID
            subject: 学科ID
            report_setting: 报告配置
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/setting/update'
        data = {
            "classId": class_id,
            "subject": subject,
            "reportSetting": report_setting
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_subject_class_list(self, **kwargs) -> requests.Response:
        """
        查看任务报告时的学科和班级列表
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/subject-class/list'
        return self.client.get(url)
    
    @api_method()
    def handle_student_report(self, task_id: int, assign_id: int, student_ids: List[int],
                             behavior_type: str, content: str, **kwargs) -> requests.Response:
        """
        对学生作业报告的点赞、提醒（已废弃）
        
        Args:
            task_id: 任务ID
            assign_id: 任务布置ID
            student_ids: 学生ID列表
            behavior_type: 行为类型
            content: 内容
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/student/handle'
        data = {
            "taskId": task_id,
            "assignId": assign_id,
            "studentIds": student_ids,
            "behaviorType": behavior_type,
            "content": content
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_student_report_detail(self, task_id: int, assign_id: int, student_id: int, 
                                 school_id: int, **kwargs) -> requests.Response:
        """
        点击学生头像显示详情
        
        Args:
            task_id: 任务ID
            assign_id: 任务分配ID
            student_id: 学生ID
            school_id: 学校ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/student/detail'
        params = {
            "taskId": task_id,
            "assignId": assign_id,
            "studentId": student_id,
            "schoolId": school_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_internal_student_task_list(self, student_id: int, subjects: List[int], page: int = 1,
                                      page_size: int = 10, task_sub_type: Optional[int] = None,
                                      task_type: Optional[int] = None, start_time_from: Optional[int] = None,
                                      start_time_to: Optional[int] = None, deadline_from: Optional[int] = None,
                                      deadline_to: Optional[int] = None, sort_by: Optional[str] = None,
                                      sort_type: Optional[str] = None, **kwargs) -> requests.Response:
        """
        查学生的任务列表（已废弃）
        
        Args:
            student_id: 学生ID
            subjects: 学科列表
            page: 页码
            page_size: 每页数量
            task_sub_type: 任务子类型（可选）
            task_type: 任务类型（可选）
            start_time_from: 任务开始时间>=（可选）
            start_time_to: 任务开始时间<（可选）
            deadline_from: 任务截止时间>=（可选）
            deadline_to: 任务截止时间<（可选）
            sort_by: 排序字段（可选）
            sort_type: 排序方式（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/internal/api/v1/student/task/list'
        data: Dict[str, Any] = {
            "studentId": student_id,
            "subjecs": subjects,
            "page": page,
            "pageSize": page_size
        }
        if task_sub_type is not None:
            data["taskSubType"] = task_sub_type
        if task_type is not None:
            data["taskType"] = task_type
        if start_time_from:
            data["startTimeFrom"] = start_time_from
        if start_time_to:
            data["startTimeTo"] = start_time_to
        if deadline_from:
            data["deadlineFrom"] = deadline_from
        if deadline_to:
            data["deadlineTo"] = deadline_to
        if sort_by:
            data["sortBy"] = sort_by
        if sort_type:
            data["sortType"] = sort_type
        return self.client.post(url, json=data)
    
    # ==================== 消息管理接口 ====================
    
    @api_method()
    def get_message_list(self, page: int = 1, page_size: int = 20, **kwargs) -> requests.Response:
        """
        获取消息列表
        
        Args:
            page: 页码
            page_size: 页码大小
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/message/list'
        params = {
            "page": page,
            "page_size": page_size
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_unread_messages(self, page: int = 1, page_size: int = 20, **kwargs) -> requests.Response:
        """
        获取未读消息列表
        
        Args:
            page: 页码
            page_size: 页码大小
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/message/unread'
        params = {
            "page": page,
            "page_size": page_size
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_unread_message_count(self, **kwargs) -> requests.Response:
        """
        获取未读消息数量
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/message/unread/count'
        return self.client.get(url)
    
    @api_method()
    def mark_messages_as_read(self, message_ids: List[int], **kwargs) -> requests.Response:
        """
        标记消息为已读
        
        Args:
            message_ids: 消息ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/message/read'
        data = {
            "message_ids": message_ids
        }
        return self.client.post(url, json=data)

    
    # ==================== 反馈管理接口（新增） ====================
    
    @api_method()
    def get_feedback_types_v2(self, feedback_type: str, **kwargs) -> requests.Response:
        """
        获取反馈类型配置
        
        Args:
            feedback_type: 反馈场景类型（course_content/question_content/video_mv）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/feedback/types'
        params = {
            "feedbackType": feedback_type
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def save_feedback(self, feedback_type: str, description: str, device_info: Dict,
                     grade_id: int, class_id: int, version: str, widget_index: str,
                     feedback_widget_name: str, feedback_phase_id: str, feedback_source_client_id: str,
                     feedback_question_version_id: int, feedback_sub_type: Optional[List[str]] = None,
                     feedback_source: Optional[str] = None, course_id: Optional[int] = None,
                     question_id: Optional[int] = None, subject_id: Optional[int] = None,
                     screenshot_urls: Optional[List[str]] = None, **kwargs) -> requests.Response:
        """
        提交反馈
        
        Args:
            feedback_type: 反馈类型
            description: 描述
            device_info: 设备信息
            grade_id: 年级ID
            class_id: 班级ID
            version: 版本号
            widget_index: 组件索引
            feedback_widget_name: 组件名称
            feedback_phase_id: 学段ID
            feedback_source_client_id: 来源客户端ID
            feedback_question_version_id: 问题版本
            feedback_sub_type: 反馈子类型（可选）
            feedback_source: 反馈来源（可选）
            course_id: 课程ID（可选）
            question_id: 问题ID（可选）
            subject_id: 学科ID（可选）
            screenshot_urls: 截图URL列表（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/feedback/save'
        data: Dict[str, Any] = {
            "feedbackType": feedback_type,
            "description": description,
            "deviceInfo": device_info,
            "gradeId": grade_id,
            "classId": class_id,
            "version": version,
            "widgetIndex": widget_index,
            "feedbackWidgetName": feedback_widget_name,
            "feedbackPhaseId": feedback_phase_id,
            "feedbackSourceClientId": feedback_source_client_id,
            "feedbackQuestionVersionId": feedback_question_version_id
        }
        if feedback_sub_type:
            data["feedbackSubType"] = feedback_sub_type
        if feedback_source:
            data["feedbackSource"] = feedback_source
        if course_id:
            data["courseId"] = course_id
        if question_id:
            data["questionId"] = question_id
        if subject_id:
            data["subjectId"] = subject_id
        if screenshot_urls:
            data["screenshotUrls"] = screenshot_urls
        return self.client.post(url, json=data)
    
    @api_method()
    def get_feedback_upload_url(self, feedback_type: str, file_name: str, **kwargs) -> requests.Response:
        """
        获取上传截图上传URL
        
        Args:
            feedback_type: 反馈类型
            file_name: 截图名称
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/feedback/upload/presignedURL'
        data = {
            "feedbackType": feedback_type,
            "fileName": file_name
        }
        return self.client.post(url, json=data)
    
    # ==================== 学生详情接口（新增） ====================
    
    @api_method()
    def get_student_answers(self, task_id: int, assign_id: int, student_id: int,
                           page: int = 1, limit: int = 20, **kwargs) -> requests.Response:
        """
        获取学生答题详情
        
        Args:
            task_id: 任务ID
            assign_id: 布置ID
            student_id: 学生ID
            page: 页码
            limit: 每页数量
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-answers'
        data = {
            "taskId": task_id,
            "assignId": assign_id,
            "studentId": student_id,
            "page": page,
            "limit": limit
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_assign_answer_details(self, task_id: int, assign_id: int, **kwargs) -> requests.Response:
        """
        获取任务布置答题详情
        
        Args:
            task_id: 任务ID
            assign_id: 布置ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/assign-answer-details'
        data = {
            "taskId": task_id,
            "assignId": assign_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_answer_statistics(self, task_id: int, assign_id: int, **kwargs) -> requests.Response:
        """
        获取答题统计数据
        
        Args:
            task_id: 任务ID
            assign_id: 布置ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/answer-statistics'
        data = {
            "taskId": task_id,
            "assignId": assign_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_answer_accuracy(self, task_id: int, assign_id: int, **kwargs) -> requests.Response:
        """
        获取题目正确率
        
        Args:
            task_id: 任务ID
            assign_id: 布置ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/answer-accuracy'
        data = {
            "taskId": task_id,
            "assignId": assign_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_question_answers(self, task_id: int, assign_id: int, **kwargs) -> requests.Response:
        """
        获取题目答题数据
        
        Args:
            task_id: 任务ID
            assign_id: 布置ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/question-answers'
        data = {
            "taskId": task_id,
            "assignId": assign_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_answer_time(self, task_id: int, assign_id: int, **kwargs) -> requests.Response:
        """
        获取答题时间统计
        
        Args:
            task_id: 任务ID
            assign_id: 布置ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/answer-time'
        data = {
            "taskId": task_id,
            "assignId": assign_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_student_course_accuracy(self, student_id: int, task_id: int, **kwargs) -> requests.Response:
        """
        获取学生课程正确率
        
        Args:
            student_id: 学生ID
            task_id: 任务ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-course-accuracy'
        data = {
            "studentId": student_id,
            "taskId": task_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_student_question_answers(self, student_id: int, assign_id: int, **kwargs) -> requests.Response:
        """
        获取学生指定题目答题结果
        
        Args:
            student_id: 学生ID
            assign_id: 布置ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-question-answers'
        data = {
            "studentId": student_id,
            "assignId": assign_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def create_student_details(self, task_id: int, assign_id: int, student_id: int, **kwargs) -> requests.Response:
        """
        创建学生答题详情
        
        Args:
            task_id: 任务ID
            assign_id: 布置ID
            student_id: 学生ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-details'
        data = {
            "taskId": task_id,
            "assignId": assign_id,
            "studentId": student_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def create_student_details_batch(self, details: List[Dict], **kwargs) -> requests.Response:
        """
        批量创建学生答题详情
        
        Args:
            details: 学生详情列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-details-batch'
        data = {
            "details": details
        }
        return self.client.post(url, json=data)
    
    # ==================== 学生报告接口（新增） ====================
    
    @api_method()
    def handle_student_reports(self, task_id: int, assign_id: int, action: str, **kwargs) -> requests.Response:
        """
        获取学生任务报告列表或创建学生任务报告
        
        Args:
            task_id: 任务ID
            assign_id: 布置ID
            action: 操作类型（query/create）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-reports'
        data = {
            "taskId": task_id,
            "assignId": assign_id,
            "action": action
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_student_report(self, task_id: int, assign_id: int, student_id: int, **kwargs) -> requests.Response:
        """
        获取单个学生任务报告
        
        Args:
            task_id: 任务ID
            assign_id: 布置ID
            student_id: 学生ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-report'
        data = {
            "taskId": task_id,
            "assignId": assign_id,
            "studentId": student_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def count_student_tasks(self, student_id: int, **kwargs) -> requests.Response:
        """
        统计学生任务数量
        
        Args:
            student_id: 学生ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-task-count'
        data = {
            "studentId": student_id
        }
        return self.client.post(url, json=data)

    
    # ==================== 课堂行为分类接口 ====================
    
    @api_method()
    def get_behavior_category(self, classroom_id: int, **kwargs) -> requests.Response:
        """
        课堂表扬关注提醒行为分类列表
        
        Args:
            classroom_id: 课堂ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/class/behavior-category'
        params = {
            "classroomId": classroom_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_student_classroom_detail_v2(self, student_id: str, classroom_id: str, **kwargs) -> requests.Response:
        """
        学生个人课堂详情
        
        Args:
            student_id: 学生ID
            classroom_id: 课堂ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/student/classroom-detail'
        params = {
            "studentId": student_id,
            "classroomId": classroom_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_classroom_behavior_summary(self, classroom_id: int, **kwargs) -> requests.Response:
        """
        课后汇总
        
        Args:
            classroom_id: 课堂ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/classroom/behavior-summary'
        params = {
            "classroomId": classroom_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_offline_communication_templates(self, **kwargs) -> requests.Response:
        """
        评价模板
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/offline-communication/templates'
        return self.client.get(url)
    
    @api_method()
    def get_classroom_status(self, classroom_id: str, **kwargs) -> requests.Response:
        """
        获取班级名称和上下课状态
        
        Args:
            classroom_id: 课堂ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/schedule/classroom/status'
        params = {
            "classroomId": classroom_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def handle_student_behavior(self, student_ids: List[int], behavior_type: str, 
                               classroom_id: Optional[int] = None, content: Optional[str] = None,
                               task_id: Optional[int] = None, assign_id: Optional[int] = None,
                               **kwargs) -> requests.Response:
        """
        合并点赞提醒接口
        
        Args:
            student_ids: 学生ID列表
            behavior_type: 行为类型（praise/attention/task_praise/task_attention）
            classroom_id: 课堂ID（可选）
            content: 内容（可选）
            task_id: 任务ID（可选）
            assign_id: 布置ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/student/handle'
        data: Dict[str, Any] = {
            "studentIds": student_ids,
            "behaviorType": behavior_type
        }
        if classroom_id:
            data["classroomId"] = classroom_id
        if content:
            data["content"] = content
        if task_id:
            data["taskId"] = task_id
        if assign_id:
            data["assignId"] = assign_id
        return self.client.post(url, json=data)
    
    @api_method()
    def get_latest_behavior(self, classroom_id: str, **kwargs) -> requests.Response:
        """
        课堂最新学生行为列表
        
        Args:
            classroom_id: 课堂ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/behavior/class/latest-behavior'
        params = {
            "classroomId": classroom_id
        }
        return self.client.get(url, params=params)

    
    # ==================== 任务类型和树结构接口 ====================
    
    @api_method()
    def get_task_types(self, **kwargs) -> requests.Response:
        """
        获取老师拥有的学科和任务类型
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/type'
        return self.client.get(url)
    
    @api_method()
    def get_knowledge_tree_list(self, subject: int, **kwargs) -> requests.Response:
        """
        获取知识点类型树的列表
        
        Args:
            subject: 学科
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/knowledge-tree/list'
        params = {
            "subject": subject
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_knowledge_tree_detail(self, base_tree_id: int, **kwargs) -> requests.Response:
        """
        获取知识点类型树的详情
        
        Args:
            base_tree_id: 基础树ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/knowledge-tree/detail'
        params = {
            "baseTreeId": base_tree_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_chapter_tree_list(self, subject: int, **kwargs) -> requests.Response:
        """
        获取教材类型树的列表
        
        Args:
            subject: 学科
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/chapter-tree/list'
        params = {
            "subject": subject
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_chapter_tree_detail(self, biz_tree_id: int, **kwargs) -> requests.Response:
        """
        获取教材类型树的详情
        
        Args:
            biz_tree_id: 业务树ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/chapter-tree/detail'
        params = {
            "bizTreeId": biz_tree_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_course_practice_list(self, subject: int, biz_tree_id: int, 
                                 biz_tree_node_id: int, **kwargs) -> requests.Response:
        """
        获取教材章节（业务树节点）的AI课和巩固练习列表
        
        Args:
            subject: 学科
            biz_tree_id: 业务树ID
            biz_tree_node_id: 业务树节点ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/course-practice/list'
        params = {
            "subject": subject,
            "bizTreeId": biz_tree_id,
            "bizTreeNodeId": biz_tree_node_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_question_set_detail(self, question_set_id: int, **kwargs) -> requests.Response:
        """
        获取题集（巩固练习）详情
        
        Args:
            question_set_id: 题集ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/question-set/detail'
        params = {
            "questionSetId": question_set_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_question_enums(self, **kwargs) -> requests.Response:
        """
        获取查询题目时的下拉框枚举值
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/question/enums'
        return self.client.get(url)
    
    @api_method()
    def search_question_list(self, subject: int, question_province: List[int], 
                            base_tree_node_ids: List[int], biz_tree_node_ids: Optional[List[int]] = None,
                            keyword: Optional[str] = None, question_type: Optional[List[int]] = None,
                            question_difficult: Optional[List[int]] = None, question_years: Optional[List[int]] = None,
                            page: int = 1, page_size: int = 20, sort: str = "createTime",
                            **kwargs) -> requests.Response:
        """
        查询题目列表
        
        Args:
            subject: 学科
            question_province: 省份列表
            base_tree_node_ids: 基础树（知识点）ID列表
            biz_tree_node_ids: 业务树（章节）ID列表（可选）
            keyword: 关键词（可选）
            question_type: 题型列表（可选）
            question_difficult: 难度列表（可选）
            question_years: 年份列表（可选）
            page: 页码
            page_size: 每页数量
            sort: 排序字段
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/question/list/search'
        data: Dict[str, Any] = {
            "subject": subject,
            "questionProvince": question_province,
            "baseTreeNodeIds": base_tree_node_ids,
            "page": page,
            "pageSize": page_size,
            "sort": sort
        }
        if biz_tree_node_ids:
            data["bizTreeNodeIds"] = biz_tree_node_ids
        if keyword:
            data["keyword"] = keyword
        if question_type:
            data["questionType"] = question_type
        if question_difficult:
            data["questionDifficult"] = question_difficult
        if question_years:
            data["questionYears"] = question_years
        return self.client.post(url, json=data)
    
    @api_method()
    def get_question_detail_by_ids(self, question_ids: List[str], **kwargs) -> requests.Response:
        """
        根据多个ID查题目详情
        
        Args:
            question_ids: 题目ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/question/detail'
        data = {
            "questionIds": question_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def create_task_management(self, subject: int, task_type: int, task_name: str,
                              teacher_comment: str, resources: List[Dict], student_groups: List[Dict],
                              task_info: Optional[str] = None, biz_tree_id: Optional[int] = None,
                              **kwargs) -> requests.Response:
        """
        创建任务（任务管理接口）
        
        Args:
            subject: 学科
            task_type: 任务类型
            task_name: 任务名称
            teacher_comment: 教师评论
            resources: 资源列表
            student_groups: 学生群组列表
            task_info: 任务信息（可选）
            biz_tree_id: 业务树ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/management/create'
        data: Dict[str, Any] = {
            "subject": subject,
            "taskType": task_type,
            "taskName": task_name,
            "teacherComment": teacher_comment,
            "resources": resources,
            "studentGroups": student_groups
        }
        if task_info:
            data["taskInfo"] = task_info
        if biz_tree_id:
            data["bizTreeId"] = biz_tree_id
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_task_management(self, task_ids: List[int], **kwargs) -> requests.Response:
        """
        删除任务（任务管理接口）
        
        Args:
            task_ids: 任务ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/management/delete'
        data = {
            "taskIds": task_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def update_task_management(self, task_id: int, task_name: Optional[str] = None, **kwargs) -> requests.Response:
        """
        更新任务名称（任务管理接口）
        
        Args:
            task_id: 任务ID
            task_name: 任务名称（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/management/update'
        data: Dict[str, Any] = {
            "taskId": task_id
        }
        if task_name:
            data["taskName"] = task_name
        return self.client.post(url, json=data)
    
    @api_method()
    def get_task_management_detail(self, task_id: str, **kwargs) -> requests.Response:
        """
        查询单个任务详情
        
        Args:
            task_id: 任务ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/management/detail'
        params = {
            "taskId": task_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def update_task_assign_management(self, assign_id: int, start_time: Optional[int] = None,
                                     deadline: Optional[int] = None, **kwargs) -> requests.Response:
        """
        更新任务下单个班级的截止时间（任务管理接口）
        
        Args:
            assign_id: 任务分配ID
            start_time: 开始时间（可选）
            deadline: 截止时间（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/management/assign/update'
        data: Dict[str, Any] = {
            "assignId": assign_id
        }
        if start_time:
            data["startTime"] = start_time
        if deadline:
            data["deadline"] = deadline
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_task_assign(self, task_id: int, assign_ids: List[int], **kwargs) -> requests.Response:
        """
        删除任务下的单个班级
        
        Args:
            task_id: 任务ID
            assign_ids: 分配ID数组
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/management/assign/delete'
        data = {
            "taskId": task_id,
            "assignIds": assign_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_ai_course_preview(self, biz_tree_node_id: int, **kwargs) -> requests.Response:
        """
        获取AI课预览详情
        
        Args:
            biz_tree_node_id: 业务树节点ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/course/ai-course/preview'
        params = {
            "bizTreeNodeId": biz_tree_node_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_biztree_node_detail(self, biz_tree_node_ids: List[str], **kwargs) -> requests.Response:
        """
        获取业务树节点的详情
        
        Args:
            biz_tree_node_ids: 业务树节点ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/biztree-node/detail'
        params = {
            "bizTreeNodeIds": biz_tree_node_ids
        }
        return self.client.post(url, params=params)
    
    @api_method()
    def get_question_enums_needed(self, need_list: List[str], **kwargs) -> requests.Response:
        """
        按需获取查询题目时的下拉框枚举值
        
        Args:
            need_list: 需要的枚举类型列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/question/enums/needed'
        data = {
            "needList": need_list
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_region_enums(self, **kwargs) -> requests.Response:
        """
        获取题库相关地区信息，包括省份、地级市、县级地区
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/question/enums/get/region'
        return self.client.get(url)

    
    # ==================== 资源管理接口（新增） ====================
    
    @api_method()
    def get_school_detail(self, **kwargs) -> requests.Response:
        """
        获取学校学科与年级列表
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/school/detail'
        return self.client.post(url, json={})
    
    @api_method()
    def delete_teacher_resource(self, teacher_resource_id: int, **kwargs) -> requests.Response:
        """
        删除资源
        
        Args:
            teacher_resource_id: 教师资源ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/teacher/deleteResource'
        data = {
            "teacherResourceId": teacher_resource_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_teacher_resource_list(self, subject: List[int], grade: List[int], page: int, page_size: int, **kwargs) -> requests.Response:

        """
        资源列表
        
        Args:
            resource_name: 资源名称
            subject: 学科列表
            phase: 学段列表
            grade: 年级列表
            file_type: 文件类型
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/teacher/resource/list'
        data = {
            "subject": subject,
            'grade': grade,
            "page": page,
            "pageSize": page_size
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_preview_address(self, **kwargs) -> requests.Response:
        """
        获取预览图片或视频地址
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/getPreViewImageOrVideoAddress'
        return self.client.post(url, json={})
    
    @api_method()
    def get_resource_task_report_detail(self, assign_id: int, task_id: int, **kwargs) -> requests.Response:
        """
        获取资源任务报告
        
        Args:
            assign_id: 班级ID
            task_id: 任务ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/task/report/getTaskReportDetail'
        data = {
            "assignId": assign_id,
            "taaskId": task_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_resource_task_report(self, assign_id: int, task_id: int, **kwargs) -> requests.Response:
        """
        获取资源任务报告
        
        Args:
            assign_id: 班级ID
            task_id: 任务ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/task/report/getTaskResourceReport'
        data = {
            "assignId": assign_id,
            "taskId": task_id
        }
        return self.client.get(url, params=data)
    
    
    @api_method()
    def get_preview_resources(self, resource_id: str, **kwargs) -> requests.Response:
        """
        获取预览token
        
        Args:
            resource_id: 资源ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/getPreViewResources'
        data = {
            "resourceId": resource_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_class_resource_task_report(self, assign_ids: List[int], **kwargs) -> requests.Response:
        """
        获取班级任务报告
        
        Args:
            assign_ids: 班级ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/task/report/getClassResourceTaskReport'
        data = {
            "assignIds": assign_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_upload_token(self, origin_file: str, file_type: str, **kwargs) -> requests.Response:
        """
        获取资源上传令牌
        
        Args:
            origin_file: 原始文件名
            file_type: 文件类型
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/upload/token'
        data = {
            "originFile": origin_file,
            "fileType": file_type
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def add_teacher_resource(self, original_file_name: str, file_size_bytes: int, 
                            object_key: str, **kwargs) -> requests.Response:
        """
        添加资源
        
        Args:
            original_file_name: 原始文件名
            file_size_bytes: 文件大小（字节）
            object_key: 对象键
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/teacher/addResource'
        data = {
            "originalFileName": original_file_name,
            "fileSizebytes": file_size_bytes,
            "objectKey": object_key
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def update_teacher_resource(self, teacher_resource_db_id: int, user_file_name: str,
                               subject: List[int], phase: List[int], grade: List[int],
                               generate_channel: int, **kwargs) -> requests.Response:
        """
        更新资源
        
        Args:
            teacher_resource_db_id: 教师资源数据库ID
            user_file_name: 用户文件名
            subject: 学科列表
            phase: 学段列表
            grade: 年级列表
            generate_channel: 生成渠道
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/teacher/updateResource'
        data = {
            "teacherResourceDbId": teacher_resource_db_id,
            "userFileName": user_file_name,
            "subject": subject,
            "phase": phase,
            "grade": grade,
            "generateChannel": generate_channel
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_document_preview_token(self, resource_id: str, **kwargs) -> requests.Response:
        """
        获取预览令牌
        
        Args:
            resource_id: 资源ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/getDocumentPreviewToken'
        params = {
            "resourceId": resource_id
        }
        return self.client.post(url, params=params)
    
    @api_method()
    def refresh_document_preview_token(self, access_token: str, refresh_token: str, **kwargs) -> requests.Response:
        """
        刷新预览令牌
        
        Args:
            access_token: 访问令牌
            refresh_token: 刷新令牌
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/refreshDocumentPreviewToken'
        data = {
            "accessToken": access_token,
            "refreshToken": refresh_token
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_school_based_chapter_tree_list(self, subject: int, keyword: Optional[str] = None,
                                          grade: Optional[str] = None, **kwargs) -> requests.Response:
        """
        获取校本资源教材的列表
        
        Args:
            subject: 学科
            keyword: 关键词（可选）
            grade: 年级（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/chapter-tree/list'
        params: Dict[str, Any] = {
            "subject": subject
        }
        if keyword:
            params["keyword"] = keyword
        if grade:
            params["grade"] = grade
        return self.client.get(url, params=params)
    
    @api_method()
    def get_school_based_chapter_tree_detail(self, sup_tree_id: int, **kwargs) -> requests.Response:
        """
        获取校本教材详情
        
        Args:
            sup_tree_id: 校本树ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/chapter-tree/detail'
        params = {
            "supTreeId": sup_tree_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_sup_question_list(self, sup_tree_node_ids: int, page: str = "1", 
                              page_size: str = "20", subject: Optional[int] = None,
                              **kwargs) -> requests.Response:
        """
        获取校本资源某个章节下的练习题
        
        Args:
            sup_tree_node_ids: 校本树节点ID
            page: 页码
            page_size: 每页数量
            subject: 学科（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/sup-question/list'
        params: Dict[str, Any] = {
            "supTreeNodeIds": sup_tree_node_ids,
            "page": page,
            "pageSize": page_size
        }
        if subject:
            params["subject"] = subject
        return self.client.get(url, params=params)
    
    @api_method()
    def get_recent_school_resources(self, subject: str, **kwargs) -> requests.Response:
        """
        获取最近布置过的校本资源
        
        Args:
            subject: 学科
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/resource/recent-school-resources'
        params = {
            "subject": subject
        }
        return self.client.get(url, params=params)

    
    # ==================== 工具类接口 ====================
    
    @api_method()
    def convert_classroom_id_from_study_center(self, school_id: int, class_id: int, 
                                               teacher_id: int, behavior_type: str, context: str,
                                               classroom_id: Optional[int] = None,
                                               communication_session_id: Optional[str] = None,
                                               **kwargs) -> requests.Response:
        """
        学习中心classroomid转回教室classroomid
        
        Args:
            school_id: 学校ID
            class_id: 班级ID
            teacher_id: 教师ID
            behavior_type: 行为类型
            context: 上下文
            classroom_id: 课堂ID（可选）
            communication_session_id: 会话ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/internal/api/v1/utils/classroom-id/convert-from-study-center'
        data: Dict[str, Any] = {
            "school_id": school_id,
            "class_id": class_id,
            "teacher_id": teacher_id,
            "behavior_type": behavior_type,
            "context": context
        }
        if classroom_id:
            data["classroom_id"] = classroom_id
        if communication_session_id:
            data["communication_session_id"] = communication_session_id
        return self.client.post(url, json=data)
    
    @api_method()
    def convert_classroom_id_to_study_center(self, school_id: int, class_id: int,
                                            teacher_id: int, behavior_type: str, context: str,
                                            classroom_id: Optional[int] = None,
                                            communication_session_id: Optional[str] = None,
                                            **kwargs) -> requests.Response:
        """
        classroomid转换到学习中心
        
        Args:
            school_id: 学校ID
            class_id: 班级ID
            teacher_id: 教师ID
            behavior_type: 行为类型
            context: 上下文
            classroom_id: 课堂ID（可选）
            communication_session_id: 会话ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1utils/classroom-id/convert-to-study-center'
        data: Dict[str, Any] = {
            "school_id": school_id,
            "class_id": class_id,
            "teacher_id": teacher_id,
            "behavior_type": behavior_type,
            "context": context
        }
        if classroom_id:
            data["classroom_id"] = classroom_id
        if communication_session_id:
            data["communication_session_id"] = communication_session_id
        return self.client.post(url, json=data)
    
    @api_method()
    def check_biztree_nodes_exist(self, **kwargs) -> requests.Response:
        """
        检查知识点是否有关联任务
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/internal/api/v1/task/check-biztree-nodes-exist'
        return self.client.post(url, json={})
    
    @api_method()
    def report_learning_behavior(self, behavior_data: List[Dict], device_info: Dict,
                                student_info: Dict, **kwargs) -> requests.Response:
        """
        上报页面巩固练习
        
        Args:
            behavior_data: 行为数据列表
            device_info: 设备信息
            student_info: 学生信息
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/internal/learning-statistics/behavior-report'
        data = {
            "behaviorData": behavior_data,
            "deviceInfo": device_info,
            "studentInfo": student_info
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_student_ask_data_list(self, **kwargs) -> requests.Response:
        """
        获取学生提问数据列表
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/learning-situation/studentAskDataList'
        return self.client.post(url, json={})
    
    @api_method()
    def get_student_latest_behavior(self, classroom_id: str, **kwargs) -> requests.Response:
        """
        最新行为列表
        
        Args:
            classroom_id: 课堂ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/internal/learning-statistics/student-latest-behavior'
        params = {
            "classroomId": classroom_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def cache_schedule(self, **kwargs) -> requests.Response:
        """
        缓存课表
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/internal/schedule/cache'
        return self.client.post(url, json={})
    
    # ==================== 数据看板接口 ====================
    
    @api_method()
    def get_teacher_week_data(self, week_start: Optional[str] = None, 
                             week_end: Optional[str] = None, **kwargs) -> requests.Response:
        """
        老师本周和多周的数据整合
        
        Args:
            week_start: 周开始日期（可选）
            week_end: 周结束日期（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/teacher-Board/week/teacher'
        params = {}
        if week_start:
            params["week_start"] = week_start
        if week_end:
            params["week_end"] = week_end
        return self.client.get(url, params=params)
    
    @api_method()
    def get_student_week_data(self, week_start: Optional[str] = None,
                             week_end: Optional[str] = None, **kwargs) -> requests.Response:
        """
        学生本周和多周的数据整合
        
        Args:
            week_start: 周开始日期（可选）
            week_end: 周结束日期（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/teacher-Board/week/student'
        params = {}
        if week_start:
            params["week_start"] = week_start
        if week_end:
            params["week_end"] = week_end
        return self.client.get(url, params=params)
    
    @api_method()
    def get_week_other_norm(self, week_start: Optional[str] = None,
                           week_end: Optional[str] = None, **kwargs) -> requests.Response:
        """
        本周其他数据整合
        
        Args:
            week_start: 周开始日期（可选）
            week_end: 周结束日期（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/teacher-Board/week/other/norm'
        params = {}
        if week_start:
            params["week_start"] = week_start
        if week_end:
            params["week_end"] = week_end
        return self.client.get(url, params=params)
    
    @api_method()
    def get_teacher_use_situation(self, week_start: Optional[List[str]] = None,
                                 week_end: Optional[str] = None, **kwargs) -> requests.Response:
        """
        教师使用情况
        
        Args:
            week_start: 周开始日期列表（可选）
            week_end: 周结束日期（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/teacher-Board/teacher/use/situation'
        params = {}
        if week_start:
            params["week_start"] = week_start
        if week_end:
            params["week_end"] = week_end
        return self.client.get(url, params=params)
    
    @api_method()
    def get_class_use_situation(self, week_start: Optional[str] = None,
                               week_end: Optional[str] = None, **kwargs) -> requests.Response:
        """
        班级使用情况
        
        Args:
            week_start: 周开始日期（可选）
            week_end: 周结束日期（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/teacher-Board/class/use/situation'
        params = {}
        if week_start:
            params["week_start"] = week_start
        if week_end:
            params["week_end"] = week_end
        return self.client.get(url, params=params)
    
    @api_method()
    def get_subject_learning_detail(self, week_start: Optional[str] = None,
                                   week_end: Optional[str] = None, grade: Optional[int] = None,
                                   **kwargs) -> requests.Response:
        """
        学科学情列表
        
        Args:
            week_start: 周开始日期（可选）
            week_end: 周结束日期（可选）
            grade: 年级（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/teacher-Board/subject/learning/detail'
        params = {}
        if week_start:
            params["week_start"] = week_start
        if week_end:
            params["week_end"] = week_end
        if grade:
            params["grade"] = grade
        return self.client.get(url, params=params)
    
    @api_method()
    def get_teacher_use_list(self, page: int = 1, page_size: int = 10,
                           grade: Optional[int] = None, subject: Optional[int] = None,
                           week_start: Optional[str] = None, week_end: Optional[str] = None,
                           **kwargs) -> requests.Response:
        """
        教师使用情况列表
        
        Args:
            page: 页码
            page_size: 每页数量
            grade: 年级（可选）
            subject: 学科（可选）
            week_start: 周开始日期（可选）
            week_end: 周结束日期（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/teacher-Board/teacher/use/list'
        params: Dict[str, Any] = {
            "page": page,
            "page_size": page_size
        }
        if grade:
            params["grade"] = grade
        if subject:
            params["subject"] = subject
        if week_start:
            params["week_start"] = week_start
        if week_end:
            params["week_end"] = week_end
        return self.client.get(url, params=params)
    
    @api_method()
    def get_class_use_list(self, page: int = 1, page_size: int = 10,
                          grade: Optional[int] = None, subject: Optional[str] = None,
                          week_start: Optional[str] = None, week_end: Optional[str] = None,
                          **kwargs) -> requests.Response:
        """
        班级使用情况列表
        
        Args:
            page: 页码
            page_size: 每页数量
            grade: 年级（可选）
            subject: 学科（可选）
            week_start: 周开始日期（可选）
            week_end: 周结束日期（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/teacher-Board/class/use/list'
        params: Dict[str, Any] = {
            "page": page,
            "page_size": page_size
        }
        if grade:
            params["grade"] = grade
        if subject:
            params["subject"] = subject
        if week_start:
            params["week_start"] = week_start
        if week_end:
            params["week_end"] = week_end
        return self.client.get(url, params=params)
    
    @api_method()
    def get_sensorsdata_sql(self, sql_type: str, **kwargs) -> requests.Response:
        """
        调用神策并解析
        
        Args:
            sql_type: SQL类型（teacherActive/studentySchool/studentyClass/studentyGrade）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/sensorsdata/sql'
        params = {
            "sql_type": sql_type
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_school_config(self, **kwargs) -> requests.Response:
        """
        获取学校个性化配置
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/school-config'
        return self.client.get(url)


class StudentDataUploadService(BaseService):
    def __init__(self, env):
        """初始化学生API服务"""
        headers = {
                "Content-Type": "application/json",
                "User-Agent": "AutoTest/1.0",
                "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo2NzQsInVzZXJuYW1lIjoi5L-u57un5LyfIiwidXNlcl9waG9uZSI6Ill6RTBOR1EzTVRrNFltRmpaVE00TlRJeE5URmtZbVF3WldRM1lXSXpOVEk9IiwidXNlcl9zY2hvb2xfaWQiOjAsImV4cCI6MTc2MDY2ODU3MiwiaWF0IjoxNzU4ODY4NTcyfQ.nG7Gm1aDCghEplVtvH7x_rQ_Gq0l8qnAQcKluBJNWuk",
                "OrganizationId": "11",
                "userTypeId": "2",
                "X-Request-Id": "bbq_test_123"
            }
        if env == 'test':
            base_url = "https://gw-stu.test.xiaoluxue.cn/behavior-agw"
        elif env == 'test2':
            base_url = "https://gw-stu.test2.xiaoluxue.cn/behavior-agw"
        elif env == 'test3':
            base_url = "https://gw-stu.test3.xiaoluxue.cn/behavior-agw"
        elif env == 'test4':
            base_url = "https://gw-stu.test4.xiaoluxue.cn/behavior-agw"
        elif env == 'prod':
            base_url = "https://gw-stu.xiaoluxue.cn/behavior-agw"
        # 禁用SSL验证以避免证书问题
        super().__init__(base_url, headers, verify_ssl=False)
        
    @api_method()
    def upload_student_learning_data(self, student_id, school_id, **kwargs) -> requests.Response:
        """
        上报学情
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/api/v1/internal/learning-statistics/behavior-report'
        data = {
                "behaviorData": [{
                    "classroomId": "test111",
                    "subject": "数学",
                    "operationType": "3",
                    "createTime": str(int(time.time()*1000))
                }],
                "deviceInfo": {
                    "appVersion": "1.2.0015",
                    "networkType": "WIFI"
                },
                "studentInfo": {
                    "avatarUrl": "https://gil-test.oss-cn-beijing.aliyuncs.com/app-student-icon/student-avatar/img_default_student-2.png",
                    "classId": 39,
                    "schoolId": school_id,
                    "schoolYearId": 1,
                    "semesterId": 120,
                    "studentId": student_id,
                    "studentName": '自动化测试同学'
                }
            }
        return self.client.post(url, json=data)