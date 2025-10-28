
from service.base_service import BaseService
from utils.decorators import api_method


class UserCenter(BaseService):
    def __init__(self, client_type, env):
        if client_type == 'teacher':
            headers = {
                "Content-Type": "application/json",
                "User-Agent": "AutoTest/1.0",
                "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo2NzQsInVzZXJuYW1lIjoi5L-u57un5LyfIiwidXNlcl9waG9uZSI6Ill6RTBOR1EzTVRrNFltRmpaVE00TlRJeE5URmtZbVF3WldRM1lXSXpOVEk9IiwidXNlcl9zY2hvb2xfaWQiOjAsImV4cCI6MTc2MDY2ODU3MiwiaWF0IjoxNzU4ODY4NTcyfQ.nG7Gm1aDCghEplVtvH7x_rQ_Gq0l8qnAQcKluBJNWuk",
                "OrganizationId": "11",
                "userTypeId": "2",
                "X-Request-Id": "bbq_test_123"
            }
            if env == 'test':
                base_url = "https://gw-tch.test.xiaoluxue.cn"
            elif env == 'test2':
                base_url = "https://gw-tch.test2.xiaoluxue.cn"
            elif env == 'test3':
                base_url = "https://gw-tch.test3.xiaoluxue.cn"
            elif env == 'test4':
                base_url = "https://gw-tch.test4.xiaoluxue.cn"
            elif env == 'prod':
                base_url = "https://gw-tch.xiaoluxue.com"
                
        elif client_type == 'student':
            headers = {
                "Content-Type": "application/json",
                "User-Agent": "AutoTest/1.0",
                "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo2NzQsInVzZXJuYW1lIjoi5L-u57un5LyfIiwidXNlcl9waG9uZSI6Ill6RTBOR1EzTVRrNFltRmpaVE00TlRJeE5URmtZbVF3WldRM1lXSXpOVEk9IiwidXNlcl9zY2hvb2xfaWQiOjAsImV4cCI6MTc2MDY2ODU3MiwiaWF0IjoxNzU4ODY4NTcyfQ.nG7Gm1aDCghEplVtvH7x_rQ_Gq0l8qnAQcKluBJNWuk",
                "OrganizationId": "11",
                "userTypeId": "2",
                "X-Request-Id": "bbq_test_123"
            }
            if env == 'test':
                base_url = "https://gw-stu.test.xiaoluxue.cn"
            elif env == 'test2':
                base_url = "https://gw-stu.test2.xiaoluxue.cn"
            elif env == 'test3':
                base_url = "https://gw-stu.test3.xiaoluxue.cn"
            elif env == 'test4':
                base_url = "https://gw-stu.test4.xiaoluxue.cn"
            elif env == 'prod':
                base_url = "https://gw-stu.xiaoluxue.com"
            
        # 禁用SSL验证以避免证书问题
        super().__init__(base_url, headers, verify_ssl=False)
    
    @api_method()
    def teacher_login(self, username, pwd):
        '''登录'''
        url = '/ucenter-api/api/v1/access/login'
        data = {
        "loginTypeId": 1,
        "platformId": 2,
        "userPhone": username,
        "verifyCode": pwd
            }
        return self.client.post(url, json=data)
        
    @api_method()
    def student_login(self, username, pwd):
        '''登录'''
        url = '/ucenter-api/api/v1/access/login'
        data = {
            "account": username,
            "isMdm": 1,
            "loginTypeId": 2,
            "password": pwd,
            "platformId": 1,
            "userPhone": "",
            "verifyCode": ""
            }
        return self.client.post(url, json=data)