
"""
学生API服务类
提供学生相关的API接口
"""
from typing import Dict, Any, Optional, List, Union
import requests
from .base_service import BaseService
from utils.decorators import api_method


class StudentApiService(BaseService):
    """学生端API服务类"""
    
    def __init__(self, env):
        """初始化学生端API服务"""
        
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
            
        headers = {
            "Content-Type": "application/json",
            "User-Agent": "AutoTest/1.0",
            "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo2NzQsInVzZXJuYW1lIjoi5L-u57un5LyfIiwidXNlcl9waG9uZSI6Ill6RTBOR1EzTVRrNFltRmpaVE00TlRJeE5URmtZbVF3WldRM1lXSXpOVEk9IiwidXNlcl9zY2hvb2xfaWQiOjAsImV4cCI6MTc2MDY2ODU3MiwiaWF0IjoxNzU4ODY4NTcyfQ.nG7Gm1aDCghEplVtvH7x_rQ_Gq0l8qnAQcKluBJNWuk",
            "userTypeId": "2",
            "X-Request-Id": "bbq_test_123",
        }
        # 禁用SSL验证以避免证书问题
        super().__init__(base_url, headers, verify_ssl=False)
    # ==================== 业务树管理接口 ====================
    
    @api_method()
    def get_tree_list(self, subject: Optional[int] = None, 
                     phase: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取业务树列表
        
        Args:
            subject: 学科ID（可选）
            phase: 学段ID（可选）
            
        Returns:
            requests.Response: 响应对象，包含业务树列表
                - list: 业务树列表，包含 bizTreeId, bizTreeType, bizTreeName, baseTreeId
                - total: 总数量
        """
        url = '/wrong-question-book-api/api/v1/tree/list'
        params = {}
        if subject is not None:
            params['subject'] = subject
        if phase is not None:
            params['phase'] = phase
        return self.client.get(url, params=params)
    
    @api_method()
    def get_tree_detail(self, biz_tree_id: int, **kwargs) -> requests.Response:
        """
        获取业务树详情
        
        Args:
            biz_tree_id: 业务树ID
            
        Returns:
            requests.Response: 响应对象，包含业务树详细信息
                - bizTreeId: 业务树ID
                - bizTreeType: 业务树类型
                - baseTreeId: 基础树ID
                - bizTreeName: 业务树名称
                - bizTreeVersion: 业务树版本
                - phase: 学段
                - subject: 学科
                - material: 教材
                - bizTreeDetail: 树节点详情（包含完整的树结构）
        """
        url = '/wrong-question-book-api/api/v1/tree/detail'
        params = {
            'bizTreeId': biz_tree_id
        }
        return self.client.get(url, params=params)
    
    # ==================== 错题管理接口-内部使用 ====================
    
    @api_method()
    def get_biztreenode_wrong_count(self, biz_tree_id: int, biz_tree_node_id_list: List[int],
                                   subject: int, phase: int, student_id: int, 
                                   **kwargs) -> requests.Response:
        """
        获取知识点错题数量（内部接口）
        
        Args:
            biz_tree_id: 业务树ID
            biz_tree_node_id_list: 业务树节点ID列表
            subject: 学科ID
            phase: 学段ID
            student_id: 学生ID
            
        Returns:
            requests.Response: 响应对象，包含各知识点的错题数量
                - nodeCountList: 节点错题统计列表
                  - bizTreeNodeId: 业务树节点ID
                  - wrongCount: 错题数量
                  - jumpUrl: 跳转URL
        """
        url = '/wrong-question-book-api/api/internal/v1/biztreenode/getwrongcount'
        data = {
            "bizTreeId": biz_tree_id,
            "bizTreeNodeIdList": biz_tree_node_id_list,
            "subject": subject,
            "phase": phase,
            "studentId": student_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def check_question_in_wrong_book(self, question_id_list: List[str], 
                                    student_id: int, **kwargs) -> requests.Response:
        """
        查询题目是否在错题本（内部接口）
        
        Args:
            question_id_list: 题目ID列表
            student_id: 学生ID
            
        Returns:
            requests.Response: 响应对象，包含题目是否在错题本的检查结果
                - checkResult: 检查结果列表
                  - questionId: 题目ID
                  - inWrongQuestion: 是否在错题本中
        """
        url = '/wrong-question-book-api/api/internal/v1/wrongquestion/check'
        data = {
            "questionIdList": question_id_list,
            "studentId": student_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_wrong_question_detail_internal(self, page: int, page_size: int, phase: int,
                                          subject: int, biz_tree_id: int, 
                                          biz_tree_node_id_list: List[int],
                                          current_question_id: str, question_history: List[Dict],
                                          student_id: int, **kwargs) -> requests.Response:
        """
        获取错题详情（给学习中心使用，内部接口）
        
        Args:
            page: 页码
            page_size: 每页数量
            phase: 学段ID
            subject: 学科ID
            biz_tree_id: 业务树ID
            biz_tree_node_id_list: 业务树节点ID列表
            current_question_id: 当前题目ID（错题 or 相似题）
            question_history: 单次entry答题历史，每个元素包含 questionId 和 questionFrom
            student_id: 学生ID
            
        Returns:
            requests.Response: 响应对象，包含错题详细信息
                - wrongDetail: 错题详情
                  - tagList: 标签列表
                  - hasNextQuestion: 是否有下一题
                  - nextQuestionId: 下一题ID
                  - hasRecommendQuestion: 是否有推荐题
                  - newRecommendQuestinId: 新推荐题ID
                  - newQuestionId: 新题目ID
        """
        url = '/wrong-question-book-api/api/internal/v1/wrongquestion/getdetail'
        data = {
            "page": page,
            "pageSize": page_size,
            "phase": phase,
            "subject": subject,
            "bizTreeId": biz_tree_id,
            "bizTreeNodeIdList": biz_tree_node_id_list,
            "currentQuestionId": current_question_id,
            "questionHistory": question_history,
            "studentId": student_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def add_wrong_question_internal(self, question_id: str, reason_title: str,
                                   reason_sub_title: str, reason_tag_list: List[int],
                                   **kwargs) -> requests.Response:
        """
        添加错题（数据补偿，内部接口）
        
        Args:
            question_id: 题目ID
            reason_title: 添加原因标题
            reason_sub_title: 添加原因副标题
            reason_tag_list: 标签ID列表
            
        Returns:
            requests.Response: 响应对象，包含添加结果
                - addResult: 添加是否成功
        """
        url = '/wrong-question-book-api/api/internal/v1/wrongquestion/addwrongquestion'
        data = {
            "questionId": question_id,
            "reasonTitle": reason_title,
            "reasonSubTitle": reason_sub_title,
            "reasonTagList": reason_tag_list
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_student_wrong_question_internal(self, question_id_list: List[str], student_id: int,
                                           subject: int, phase: int, page: Optional[int] = None,
                                           page_size: Optional[int] = None, **kwargs) -> requests.Response:
        """
        查询用户题目（内部使用）
        
        Args:
            question_id_list: 题目ID列表
            student_id: 学生ID
            subject: 学科ID
            phase: 学段ID
            page: 页码（可选）
            page_size: 每页数量（可选）
            
        Returns:
            requests.Response: 响应对象，包含用户题目信息
                - checkResult: 查询结果列表
                  - questionId: 题目ID
                  - inWrongQuestion: 是否在错题本中
        """
        url = '/wrong-question-book-api/api/internal/v1/wrongquestion/getstuwrongquestion'
        data = {
            "questionIdList": question_id_list,
            "studentId": student_id,
            "subject": subject,
            "phase": phase
        }
        if page is not None:
            data["page"] = page
        if page_size is not None:
            data["pageSize"] = page_size
        return self.client.post(url, json=data)
    
    # ==================== 错题管理接口-学生端 ====================
    
    @api_method()
    def add_wrong_question(self, question_id: str, reason_title: str, reason_sub_title: str,
                          reason_tag_list: List[int], wrong_question_source: int, subject: str, phase: str,
                          search_result: Optional[Dict[str, str]] = None, user_image: Optional[str] = None, 
                           **kwargs) -> requests.Response:
        """
        添加错题
        
        Args:
            question_id: 题目ID
            reason_title: 添加原因标题
            reason_sub_title: 添加原因副标题
            reason_tag_list: 标签ID列表
            wrong_question_source: 错题来源（0:题库, 1:拍搜）
            search_result: 搜索结果，包含 answer 和 explain 字段
            user_image: 用户上传拍照图片URL
            subject: 学科
            phase: 学段
            
        Returns:
            requests.Response: 响应对象，包含添加结果
                - addResult: 添加是否成功
        """
        url = '/wrong-question-book-api/api/v1/wrongquestion/add'
        data = {
            "questionId": question_id,
            "reasonTitle": reason_title,
            "reasonSubTitle": reason_sub_title,
            "reasonTagList": reason_tag_list,
            "wrong_question_source": wrong_question_source,
            "searchResult": search_result,
            "userImage": user_image,
            "subject": subject,
            "phase": phase
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_wrong_question(self, question_id: str, **kwargs) -> requests.Response:
        """
        移除错题
        
        Args:
            question_id: 题目ID
            
        Returns:
            requests.Response: 响应对象，包含删除结果
                - delResult: 删除是否成功
        """
        url = '/wrong-question-book-api/api/v1/wrongquestion/del'
        params = {
            'questionId': question_id
        }
        return self.client.post(url, params=params)
    
    @api_method()
    def get_wrong_question_list(self, page: int, page_size: int, phase: int, subject: int,
                               biz_tree_id: int, biz_tree_node_id_list: List[int],
                               **kwargs) -> requests.Response:
        """
        获取错题本列表
        
        Args:
            page: 页码
            page_size: 每页数量
            phase: 学段ID
            subject: 学科ID
            biz_tree_id: 业务树ID
            biz_tree_node_id_list: 业务树节点ID列表
            
        Returns:
            requests.Response: 响应对象，包含错题列表
                - questions: 题目列表，包含题目详细信息
                - total: 总数量
                - page: 当前页码
                - pageSize: 每页数量
        """
        url = '/wrong-question-book-api/api/v1/wrongquestion/list'
        data = {
            "page": page,
            "pageSize": page_size,
            "phase": phase,
            "subject": subject,
            "bizTreeId": biz_tree_id,
            "bizTreeNodeIdList": biz_tree_node_id_list
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def search_photo_question(self, user_image: str, **kwargs) -> requests.Response:
        """
        拍照搜题
        
        Args:
            user_image: 用户拍照图片URL
            
        Returns:
            requests.Response: 响应对象，包含搜索结果
                - hasSearchResult: 是否有搜索结果
                - reviewResult: 审核结果
                - questionId: 题目ID
                - subject: 学科
                - searchResult: 搜索结果，包含 answer 和 explain
        """
        url = '/wrong-question-book-api/api/v1/wrongquestion/searchphoto'
        data = {
            "userImage": user_image
        }
        return self.client.post(url, json=data)
    
    # ==================== 词书管理接口 ====================
    
    @api_method()
    def import_wordbook(self, wordbook_data, wordbook_name: str, wordbook_type: int,
                       phase: int, subject: int, material: int, grade: int,
                       biz_tree_id: int, cover_image: str,
                       story_data=None, only_check: Optional[bool] = None,
                       skip_check: Optional[bool] = None, **kwargs) -> requests.Response:
        """
        词书录入
        
        Args:
            wordbook_data: 词书数据文件（jsonl格式）
            wordbook_name: 词书名称
            wordbook_type: 词书类型
            phase: 学段
            subject: 学科
            material: 版本
            grade: 年级
            biz_tree_id: 业务树ID
            cover_image: 封面图片
            story_data: 故事数据文件（可选）
            only_check: 仅检查（可选）
            skip_check: 跳过检查（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/word-api/api/internal/v1/wordbook/import'
        files = {
            'wordbookData': wordbook_data
        }
        if story_data:
            files['storyData'] = story_data
            
        data = {
            'wordbookName': wordbook_name,
            'wordbookType': wordbook_type,
            'phase': phase,
            'subject': subject,
            'material': material,
            'grade': grade,
            'bizTreeId': biz_tree_id,
            'coverImage': cover_image
        }
        if only_check is not None:
            data['onlyCheck'] = only_check
        if skip_check is not None:
            data['skipCheck'] = skip_check
            
        return self.client.post(url, files=files, data=data)
    
    @api_method()
    def get_wordbook_list(self, material_list: List[int], page: int = 1,
                         page_size: int = 20, wordbook_type: Optional[int] = None,
                         phase_list: Optional[List[int]] = None,
                         biz_tree_ids: Optional[List[int]] = None,
                         wordbook_ids: Optional[List[str]] = None,
                         **kwargs) -> requests.Response:
        """
        获取词书列表
        
        Args:
            material_list: 版本列表
            page: 页码（默认1）
            page_size: 每页数量（默认20）
            wordbook_type: 词书类型（1-同步词书，2-非同步词书）（可选）
            phase_list: 学段筛选列表（可选）
            biz_tree_ids: 业务树节点ID列表（可选）
            wordbook_ids: 词书ID列表（可选）
            
        Returns:
            requests.Response: 响应对象，包含词书列表
                - total: 总数量
                - page: 当前页码
                - pageSize: 每页数量
                - list: 词书列表
        """
        url = '/word-api/api/internal/v1/wordbook/list'
        data = {
            "page": page,
            "pageSize": page_size,
            "materialList": material_list
        }
        if wordbook_type is not None:
            data["wordbookType"] = wordbook_type
        if phase_list is not None:
            data["phaseList"] = phase_list
        if biz_tree_ids is not None:
            data["bizTreeIds"] = biz_tree_ids
        if wordbook_ids is not None:
            data["wordbookIds"] = wordbook_ids
            
        return self.client.post(url, json=data)
    
    @api_method()
    def get_wordbook_detail(self, wordbook_id: str, **kwargs) -> requests.Response:
        """
        获取词书详情
        
        Args:
            wordbook_id: 词书ID
            
        Returns:
            requests.Response: 响应对象，包含词书详细信息
                - wordbookId: 词书ID
                - wordbookName: 词书名称
                - coverImage: 封面图片
                - wordbookType: 词书类型
                - totalWords: 单词总数
                - totalGroups: 组总数
                - totalUnits: 单元总数
                - unitList: 单元列表
        """
        url = '/word-api/api/internal/v1/wordbook/detail'
        data = {
            "wordbookId": wordbook_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_wordbook_words_by_id(self, wordbook_id: str, **kwargs) -> requests.Response:
        """
        查询词书下所有单词
        
        Args:
            wordbook_id: 词书业务ID
            
        Returns:
            requests.Response: 响应对象，包含词书的所有单词
        """
        url = '/word-api/api/internal/v1/wordbook/words/list/bywordbookid'
        data = {
            "wordbookId": wordbook_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_material_list(self, phase: int, **kwargs) -> requests.Response:
        """
        获取学段下所有版本
        
        Args:
            phase: 学段
            
        Returns:
            requests.Response: 响应对象，包含版本列表
                - materialList: 版本列表
                - hasUnSyncBook: 是否有非同步词书
        """
        url = '/word-api/api/internal/v1/wordbook/material/list'
        data = {
            "phase": phase
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_wordbook_group_detail(self, wordbook_id: str, group_id: str,
                                  **kwargs) -> requests.Response:
        """
        获取单词组详情
        
        Args:
            wordbook_id: 词书业务ID
            group_id: 词书单词组ID
            
        Returns:
            requests.Response: 响应对象，包含单词组详情
                - groupId: 单词组ID
                - wordbookId: 词书ID
                - unitId: 单元ID
                - nextGroupId: 下一组ID
                - wordList: 单词列表
                - storyInfo: 故事信息
        """
        url = '/word-api/api/internal/v1/wordbook/group/detail'
        data = {
            "wordbookId": wordbook_id,
            "groupId": group_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_wordbook_exercise_choice(self, wordbook_id: str, group_id: str,
                                    **kwargs) -> requests.Response:
        """
        获取单词组四选一练习
        
        Args:
            wordbook_id: 词书ID
            group_id: 单词组ID
            
        Returns:
            requests.Response: 响应对象，包含四选一练习题
                - list: 练习题列表
        """
        url = '/word-api/api/internal/v1/wordbook/exercise/choice'
        data = {
            "wordbookId": wordbook_id,
            "groupId": group_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_wordbook_exercise_match(self, wordbook_id: str, unit_id: str,
                                   group_id: str, **kwargs) -> requests.Response:
        """
        获取单词组连线练习
        
        Args:
            wordbook_id: 词书业务ID
            unit_id: 词书单元ID
            group_id: 词书单词组ID
            
        Returns:
            requests.Response: 响应对象，包含连线练习题
                - groupId: 单词组ID
                - words: 单词列表
        """
        url = '/word-api/api/internal/v1/wordbook/exercise/match'
        data = {
            "wordbookId": wordbook_id,
            "unitId": unit_id,
            "groupId": group_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_wordbook_words_by_ids(self, wordbook_id: str, wordbook_word_ids: List[str],
                                 **kwargs) -> requests.Response:
        """
        查询词书单词-单词ID批量查询
        
        Args:
            wordbook_id: 词书ID
            wordbook_word_ids: 词书单词业务ID列表，批量最大100
            
        Returns:
            requests.Response: 响应对象，包含单词详情列表
                - list: 单词详情列表
        """
        url = '/word-api/api/internal/v1/wordbook/words/byids'
        data = {
            "wordbookId": wordbook_id,
            "wordbookWordIds": wordbook_word_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_wordbook_words_by_text(self, wordbook_id: str, word_text_list: List[str],
                                  **kwargs) -> requests.Response:
        """
        查询词书单词-单词文本批量查询
        
        Args:
            wordbook_id: 词书业务ID
            word_text_list: 词书单词文本列表，批量最大100
            
        Returns:
            requests.Response: 响应对象，包含单词详情列表
                - list: 单词详情列表
        """
        url = '/word-api/api/internal/v1/wordbook/words/bywordtext'
        data = {
            "wordbookId": wordbook_id,
            "wordTextList": word_text_list
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def update_wordbook(self, wordbook_id: str, wordbook_name: Optional[str] = None,
                       cover_image: Optional[str] = None, phase: Optional[int] = None,
                       subject: Optional[int] = None, material: Optional[int] = None,
                       biz_tree_id: Optional[int] = None, sequence: Optional[int] = None,
                       **kwargs) -> requests.Response:
        """
        更新词书信息
        
        Args:
            wordbook_id: 词书业务ID（必填）
            wordbook_name: 词书名称（可选）
            cover_image: 封面图片链接（可选）
            phase: 学段（可选）
            subject: 学科（可选）
            material: 版本（可选）
            biz_tree_id: 业务树节点ID（可选）
            sequence: 排序（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/word-api/api/internal/v1/wordbook/update/wordbook'
        data = {
            "wordbookId": wordbook_id
        }
        if wordbook_name is not None:
            data["wordbookName"] = wordbook_name
        if cover_image is not None:
            data["coverImage"] = cover_image
        if phase is not None:
            data["phase"] = phase  # type: ignore
        if subject is not None:
            data["subject"] = subject  # type: ignore
        if material is not None:
            data["material"] = material  # type: ignore
        if biz_tree_id is not None:
            data["bizTreeId"] = biz_tree_id  # type: ignore
        if sequence is not None:
            data["sequence"] = sequence  # type: ignore
            
        return self.client.post(url, json=data)
    
    @api_method()
    def update_wordbook_unit(self, unit_id: str, wordbook_id: str,
                            unit_name: Optional[str] = None, **kwargs) -> requests.Response:
        """
        更新词书单元
        
        Args:
            unit_id: 单元ID
            wordbook_id: 词书ID
            unit_name: 单元名称（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/word-api/api/internal/v1/wordbook/update/wordbook/unit'
        data = {
            "unitId": unit_id,
            "wordbookId": wordbook_id
        }
        if unit_name is not None:
            data["unitName"] = unit_name
            
        return self.client.post(url, json=data)
    
    @api_method()
    def update_wordbook_group(self, group_id: str, wordbook_id: str, unit_id: str,
                             story_info: Dict[str, Any], **kwargs) -> requests.Response:
        """
        更新词书组
        
        Args:
            group_id: 单词组ID
            wordbook_id: 词书ID
            unit_id: 单元ID
            story_info: 故事信息，包含 textList, storyAudioUrl, storyImageUrl
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/word-api/api/internal/v1/wordbook/update/wordbook/group'
        data = {
            "groupId": group_id,
            "wordbookId": wordbook_id,
            "unitId": unit_id,
            "storyInfo": story_info
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def update_wordbook_word(self, wordbook_word_id: str, wordbook_id: str,
                            word_text: str, pronunciations: List[Dict[str, str]],
                            meanings: List[Dict[str, Any]], distractor_words: List[str],
                            **kwargs) -> requests.Response:
        """
        更新词书单词
        
        Args:
            wordbook_word_id: 词书单词ID
            wordbook_id: 词书ID
            word_text: 单词文本
            pronunciations: 发音列表，每项包含 phonetic 和 pronAudioUrl
            meanings: 释义列表，每项包含 chineseMeaning, partOfSpeech, meaningImageUrl, sequence
            distractor_words: 干扰词列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/word-api/api/internal/v1/wordbook/update/wordbook/word'
        data = {
            "wordbookWordId": wordbook_word_id,
            "wordbookId": wordbook_id,
            "wordText": word_text,
            "pronunciations": pronunciations,
            "meanings": meanings,
            "distractorWords": distractor_words
        }
        return self.client.post(url, json=data)
    
    # ==================== 工具类接口 ====================
    
    @api_method()
    def get_consts(self, get_provinces: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取枚举定义
        
        Args:
            get_provinces: 是否获取provinces信息（1:获取, 0:不获取）（可选）
            
        Returns:
            requests.Response: 响应对象，包含枚举配置
                - tags: 标签列表，每个包含 code 和 name
                - provinces: 省份列表，每个包含 name 和 code
                - canPhoto: 是否可以拍照搜题
        """
        url = '/wrong-question-book-api/api/v1/consts/consts'
        params = {}
        if get_provinces is not None:
            params['getProvinces'] = get_provinces
        return self.client.get(url, params=params)


    # ==================== Lesson相关接口 ====================
    
    @api_method()
    def get_lesson_widget_info(self, lesson_id: Optional[int] = None, 
                              widget_index: Optional[int] = None,
                              knowledge_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        课程组件详情
        
        Args:
            lesson_id: 业务树id（可选）
            widget_index: 组件下标（可选）
            knowledge_id: 知识点id（可选）
            
        Returns:
            requests.Response: 响应对象，包含课程组件详情
        """
        url = '/study-api/api/v1/lesson/widget/info'
        params = {}
        if lesson_id is not None:
            params['lessonId'] = lesson_id
        if widget_index is not None:
            params['widgetIndex'] = widget_index
        if knowledge_id is not None:
            params['knowledgeId'] = knowledge_id
        return self.client.get(url, params=params)
    
    @api_method()
    def get_lesson_info(self, knowledge_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        课程信息
        
        Args:
            knowledge_id: 知识点id（可选）
            
        Returns:
            requests.Response: 响应对象，包含课程信息
        """
        url = '/study-api/api/v1/lesson/info'
        params = {}
        if knowledge_id is not None:
            params['knowledgeId'] = knowledge_id
        return self.client.get(url, params=params)
    
    @api_method()
    def report_lesson_progress(self, lesson_id: int, widget_index: int, status: str,
                              cost_second: int, knowledge_id: int, **kwargs) -> requests.Response:
        """
        进度上报 - 主要用于文稿组件和视频组件
        
        Args:
            lesson_id: 会话id
            widget_index: 组件下标
            status: 状态 ("locked" | "unlocked" | "completed")
            cost_second: 学习时长（秒）
            knowledge_id: 知识点
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/lesson/progress/report'
        data = {
            "lessonId": lesson_id,
            "widgetIndex": widget_index,
            "status": status,
            "costSecond": cost_second,
            "knowledgeId": knowledge_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_lesson_qa_history(self, lesson_id: Optional[int] = None,
                             knowledge_id: Optional[int] = None,
                             widget_index: Optional[int] = None,
                             study_type: Optional[int] = None,  # type: ignore
                             study_session_id: Optional[int] = None,  # type: ignore
                             **kwargs) -> requests.Response:
        """
        获取历史聊天记录
        
        Args:
            lesson_id: 课程id（可选）
            knowledge_id: 知识点（可选）
            widget_index: 组件下标（可选）
            study_type: 学习类型（必填）
            study_session_id: 学习会话id（必填）
            
        Returns:
            requests.Response: 响应对象，包含历史聊天记录
        """
        url = '/study-api/api/v1/lesson/qa/history'
        params = {}
        if lesson_id is not None:
            params['lessonId'] = lesson_id
        if knowledge_id is not None:
            params['knowledgeId'] = knowledge_id
        if widget_index is not None:
            params['widgetIndex'] = widget_index
        if study_type is not None:
            params['studyType'] = study_type
        if study_session_id is not None:
            params['studySessionId'] = study_session_id
        return self.client.get(url, params=params)
    
    @api_method()
    def check_lesson_qa_is_show(self, study_session_id: Optional[int] = None, 
                               **kwargs) -> requests.Response:
        """
        是否显示问一问
        
        Args:
            study_session_id: 学习会话id（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/lesson/qa/is_show'
        params = {}
        if study_session_id is not None:
            params['studySessionId'] = study_session_id
        return self.client.get(url, params=params)
    
    @api_method()
    def lesson_qa_chat(self, lesson_id: int, message: str, question_id: int,
                      current_frame: int, widget_index: int, knowledge_id: int,
                      **kwargs) -> requests.Response:
        """
        答疑
        
        Args:
            lesson_id: 课程id
            message: 消息内容
            question_id: 习题id
            current_frame: 视频当前帧
            widget_index: 组件下标
            knowledge_id: 知识点
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/lesson/qa/chat'
        data = {
            "lessonId": lesson_id,
            "message": message,
            "questionId": question_id,
            "currentFrame": current_frame,
            "widgetIndex": widget_index,
            "knowledgeId": knowledge_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def lesson_qa_chat_stream(self, lesson_id: int, message: str, question_id: int,
                             current_frame: int, widget_index: int, knowledge_id: int,
                             **kwargs) -> requests.Response:
        """
        答疑流式返回
        
        Args:
            lesson_id: 课程id
            message: 消息内容
            question_id: 习题id
            current_frame: 视频当前帧
            widget_index: 组件下标
            knowledge_id: 知识点
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/lesson/qa/chat/stream'
        data = {
            "lessonId": lesson_id,
            "message": message,
            "questionId": question_id,
            "currentFrame": current_frame,
            "widgetIndex": widget_index,
            "knowledgeId": knowledge_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_lesson_qa_presupposed_ask(self, lesson_id: Optional[str] = None,
                                     lesson_version: Optional[str] = None,
                                     widget_index: Optional[str] = None, 
                                     **kwargs) -> requests.Response:
        """
        答疑预设问题
        
        Args:
            lesson_id: 课程id（可选）
            lesson_version: 课程版本（可选）
            widget_index: 组件下标（可选）
            
        Returns:
            requests.Response: 响应对象，包含预设问题列表
        """
        url = '/study-api/api/v1/lesson/qa/presupposed/ask'
        params = {}
        if lesson_id is not None:
            params['lessonId'] = lesson_id  # type: ignore
        if lesson_version is not None:
            params['lessonVersion'] = lesson_version  # type: ignore
        if widget_index is not None:
            params['widgetIndex'] = widget_index  # type: ignore
        return self.client.get(url, params=params)
    
    @api_method()
    def get_lesson_launch_page(self, knowledge_id: Optional[int] = None, 
                              **kwargs) -> requests.Response:
        """
        课程欢迎页信息（废弃）- 安卓使用
        
        Args:
            knowledge_id: 知识点id（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/lesson/launch_page'
        params = {}
        if knowledge_id is not None:
            params['knowledgeId'] = knowledge_id
        return self.client.get(url, params=params)
    
    # ==================== Study Session相关接口 ====================
    
    @api_method()
    def get_study_session_prepare_data(self, **kwargs) -> requests.Response:
        """
        课程预加载
        
        Returns:
            requests.Response: 响应对象，包含课程预加载数据
        """
        url = '/study-api/api/v1/study_session/prepare/data'
        return self.client.get(url)
    
    @api_method()
    def get_homework_questions(self, study_session_id: int, 
                              stage: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取作业题目列表
        
        Args:
            study_session_id: 会话ID
            stage: 作业环节，1:作答环节, 2:自评环节，默认为1获取所有列表（可选）
            
        Returns:
            requests.Response: 响应对象，包含作业题目列表
        """
        url = '/study-api/api/v1/study_session/homework/questions'
        params = {'studySessionId': study_session_id}
        if stage is not None:
            params['stage'] = stage
        return self.client.get(url, params=params)
    
    @api_method()
    def get_homework_question_detail(self, study_session_id: int, question_id: str,
                                    stage: int, other_question_ids: Optional[str] = None,
                                    **kwargs) -> requests.Response:
        """
        获取作业题目详情
        
        Args:
            study_session_id: 会话ID
            question_id: 题目ID
            stage: 要更新的作业阶段，1:作答环节, 2:自评环节
            other_question_ids: 其他题目id，多个题目用','连接（可选）
            
        Returns:
            requests.Response: 响应对象，包含作业题目详情
        """
        url = '/study-api/api/v1/study_session/homework/question/detail'
        params = {
            'studySessionId': study_session_id,
            'questionId': question_id,
            'stage': stage
        }
        if other_question_ids is not None:
            params['otherQuestionIds'] = other_question_ids  # type: ignore
        return self.client.get(url, params=params)
    
    @api_method()
    def submit_homework(self, data: Dict[str, Any], **kwargs) -> requests.Response:
        """
        提交单个作业
        
        Args:
            data: 请求数据，参考 SubmitHomeworkRequest schema
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study_session/homework/submit'
        return self.client.post(url, json=data)
    
    @api_method()
    def submit_all_homework(self, study_session_id: int, **kwargs) -> requests.Response:
        """
        提交所有作业
        
        Args:
            study_session_id: 会话ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study_session/homework/submit/all'
        data = {"studySessionId": study_session_id}
        return self.client.post(url, json=data)
    
    @api_method()
    def enter_study_session(self, study_type: int, study_session_id: Optional[int] = None,
                           knowledge_id: Optional[int] = None, knowledge_name: Optional[str] = None,
                           text_book_id: Optional[int] = None, question_set_id: Optional[int] = None,
                           lesson_id: Optional[int] = None, lesson_name: Optional[str] = None,
                           subject_id: Optional[int] = None, phase_id: Optional[int] = None,
                           question_id: Optional[str] = None, knowledge_ids: Optional[str] = None,
                           student_task_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取练习入口信息并自动创建/恢复会话
        
        Args:
            study_type: 学习类型，必须(1:AI课, 2:巩固练习, 3:拓展练习, 4:普通作业, 5:测试任务, 6:资源任务, 7:课中练习, 8:错题本练习, 99:其他)
            study_session_id: 学习会话 id（可选）
            knowledge_id: 知识点ID（可选）
            knowledge_name: 知识点名称（可选）
            text_book_id: 教材ID，巩固练习必须（可选）
            question_set_id: 题集ID，巩固练习必须（可选）
            lesson_id: 课程ID（可选）
            lesson_name: 课程名称（可选）
            subject_id: 科目 ID，错题本必须（可选）
            phase_id: 学段 ID，错题本必须（可选）
            question_id: 题目id，错题本可选（可选）
            knowledge_ids: 知识点列表，错题本可选（可选）
            student_task_id: 学生任务 ID，课后作业模式必须（可选）
            
        Returns:
            requests.Response: 响应对象，包含练习入口信息
        """
        url = '/study-api/api/v1/study_session/enter'
        params = {'studyType': study_type}
        if study_session_id is not None:
            params['studySessionId'] = study_session_id
        if knowledge_id is not None:
            params['knowledgeId'] = knowledge_id
        if knowledge_name is not None:
            params['knowledgeName'] = knowledge_name  # type: ignore
        if text_book_id is not None:
            params['textBookId'] = text_book_id
        if question_set_id is not None:
            params['questionSetId'] = question_set_id
        if lesson_id is not None:
            params['lessonId'] = lesson_id
        if lesson_name is not None:
            params['lessonName'] = lesson_name  # type: ignore
        if subject_id is not None:
            params['subjectId'] = subject_id
        if phase_id is not None:
            params['phaseId'] = phase_id
        if question_id is not None:
            params['questionId'] = question_id  # type: ignore
        if knowledge_ids is not None:
            params['knowledgeIds'] = knowledge_ids  # type: ignore
        if student_task_id is not None:
            params['studentTaskId'] = student_task_id
        return self.client.get(url, params=params)
    
    @api_method()
    def get_next_question(self, knowledge_id: int, study_type: int,
                         study_session_id: Optional[int] = None, subject_id: Optional[int] = None,
                         phase_id: Optional[int] = None, lesson_id: Optional[int] = None,
                         widget_index: Optional[int] = None, question_set_id: Optional[int] = None,
                         text_book_id: Optional[int] = None, question_id: Optional[str] = None,
                         knowledge_ids: Optional[str] = None, **kwargs) -> requests.Response:
        """
        获取下一题 - 基于掌握度的智能推题
        
        Args:
            knowledge_id: 知识点ID，必须
            study_type: 学习类型，必须(1:AI课, 2:巩固练习, 3:拓展练习, 4:普通作业, 5:测试任务, 6:资源任务, 7:课中练习, 8:错题本, 99:其他)
            study_session_id: 会话ID（可选）
            subject_id: 科目ID（可选）
            phase_id: 学段ID（可选）
            lesson_id: 课程ID（可选）
            widget_index: 组件序号，AI课必须（可选）
            question_set_id: 题集ID，巩固练习需提供（可选）
            text_book_id: 教材ID，巩固练习必须（可选）
            question_id: 指定题目Id，只有错题本有效（可选）
            knowledge_ids: 知识点列表，错题本可选（可选）
            
        Returns:
            requests.Response: 响应对象，包含下一题信息
        """
        url = '/study-api/api/v1/study_session/next_question'
        params = {
            'knowledgeId': knowledge_id,
            'studyType': study_type
        }
        if study_session_id is not None:
            params['studySessionId'] = study_session_id
        if subject_id is not None:
            params['subjectId'] = subject_id
        if phase_id is not None:
            params['phaseId'] = phase_id
        if lesson_id is not None:
            params['lessonId'] = lesson_id
        if widget_index is not None:
            params['widgetIndex'] = widget_index
        if question_set_id is not None:
            params['questionSetId'] = question_set_id
        if text_book_id is not None:
            params['textBookId'] = text_book_id
        if question_id is not None:
            params['questionId'] = question_id # type: ignore
        if knowledge_ids is not None:
            params['knowledgeIds'] = knowledge_ids # type: ignore
        return self.client.get(url, params=params)
    
    @api_method()
    def submit_answer(self, data: Dict[str, Any], **kwargs) -> requests.Response:
        """
        提交题目作答结果并获取反馈
        
        Args:
            data: 请求数据，参考 SubmitAnswerRequest schema
            
        Returns:
            requests.Response: 响应对象，包含作答反馈
        """
        url = '/study-api/api/v1/study_session/submit_answer'
        return self.client.post(url, json=data)
    
    @api_method()
    def exit_study_session(self, data: Dict[str, Any], **kwargs) -> requests.Response:
        """
        退出练习会话
        
        Args:
            data: 请求数据，包含 studySessionId, widgetIndex, questionId, answerDuration, cachedContent, sketch
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study_session/exit'
        return self.client.post(url, json=data)
    
    @api_method()
    def get_study_session_answer_detail(self, study_session_id: Optional[int] = None,
                                       question_ids: Optional[str] = None,
                                       only_wrong: Optional[bool] = None,
                                       widget_index: Optional[int] = None,
                                       **kwargs) -> requests.Response:
        """
        获取练习会话答题详情
        
        Args:
            study_session_id: 练习会话 ID（可选）
            question_ids: 题目 id，多个题目用','连接（可选）
            only_wrong: 是否只看错题（可选）
            widget_index: AI课练习需要（已废弃）（可选）
            
        Returns:
            requests.Response: 响应对象，包含答题详情
        """
        url = '/study-api/api/v1/study_session/answer_detail'
        params = {}
        if study_session_id is not None:
            params['studySessionId'] = study_session_id
        if question_ids is not None:
            params['questionIds'] = question_ids  # type: ignore
        if only_wrong is not None:
            params['onlyWrong'] = only_wrong
        if widget_index is not None:
            params['widgetIndex'] = widget_index
        return self.client.get(url, params=params)
    
    @api_method()
    def get_study_session_report(self, study_session_id: int, knowledge_id: int,
                                **kwargs) -> requests.Response:
        """
        获取AI课/巩固练习的学习报告
        
        Args:
            study_session_id: 学习会话ID
            knowledge_id: 知识点 ID
            
        Returns:
            requests.Response: 响应对象，包含学习报告
        """
        url = '/study-api/api/v1/study_session/report'
        params = {
            'studySessionId': study_session_id,
            'knowledgeId': knowledge_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def report_ai_explanation_record(self, question_id: str, study_session_id: int,
                                    version: int, record: Dict[str, Any], 
                                    **kwargs) -> requests.Response:
        """
        上报互动解题记录
        
        Args:
            question_id: 题目id
            study_session_id: 课中会话id
            version: 版本
            record: 记录数据，包含 currentProgress, stepByStepGuide
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study_session/ai_explanation_record/report'
        data = {
            "questionId": question_id,
            "studySessionId": study_session_id,
            "version": version,
            "record": record
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def check_has_next_exercise(self, study_session_id: Optional[int] = None,
                               **kwargs) -> requests.Response:
        """
        检查是否能再练一次
        
        Args:
            study_session_id: 会话id（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study_session/has_next_exercise'
        params = {}
        if study_session_id is not None:
            params['studySessionId'] = study_session_id
        return self.client.get(url, params=params)
    
    @api_method()
    def get_feedback_config(self, study_type: Optional[int] = None, 
                           **kwargs) -> requests.Response:
        """
        课程反馈配置
        
        Args:
            study_type: 学习类型（可选）
            
        Returns:
            requests.Response: 响应对象，包含反馈配置
        """
        url = '/study-api/api/v1/study_session/feedback/config'
        params = {}
        if study_type is not None:
            params['studyType'] = study_type
        return self.client.get(url, params=params)
    
    @api_method()
    def submit_feedback(self, knowledge_id: int, study_type: int, total_score: int,
                       total_score_text: str, option_list: List[Dict[str, Any]],
                       comment: str, **kwargs) -> requests.Response:
        """
        提交课程反馈
        
        Args:
            knowledge_id: 知识点id
            study_type: 学习类型(1 ai课 2 巩固练习 3 扩展练习)
            total_score: 总分
            total_score_text: 总分文本
            option_list: 选项列表
            comment: 评论
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study_session/feedback/submit'
        data = {
            "knowledgeId": knowledge_id,
            "studyType": study_type,
            "totalScore": total_score,
            "totalScoreText": total_score_text,
            "optionList": option_list,
            "comment": comment
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_study_session_history(self, page: int = 1, page_size: int = 20,
                                  start_time: Optional[int] = None, end_time: Optional[int] = None,
                                  subject_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取练习历史记录
        
        Args:
            page: 页码（从1开始）
            page_size: 每页数量
            start_time: 开始时间（UTC秒数）（可选）
            end_time: 结束时间（UTC秒数）（可选）
            subject_id: 学科 id（可选）
            
        Returns:
            requests.Response: 响应对象，包含练习历史记录
        """
        url = '/study-api/api/v1/study_session/history'
        params = {'page': page, 'pageSize': page_size}
        if start_time is not None:
            params['startTime'] = start_time
        if end_time is not None:
            params['endTime'] = end_time
        if subject_id is not None:
            params['subjectId'] = subject_id
        return self.client.get(url, params=params)
    
    @api_method()
    def submit_self_evaluation(self, data: Dict[str, Any], **kwargs) -> requests.Response:
        """
        主观题提交自评结果（废弃）
        
        Args:
            data: 请求数据，参考 SelfEvaluationRequest schema
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study_session/self_evaluation'
        return self.client.post(url, json=data)
    
    # ==================== Answer Sheet相关接口 ====================
    
    @api_method()
    def get_answer_sheet_question_groups(self, study_session_id: int,
                                        only_wrong: bool = False, **kwargs) -> requests.Response:
        """
        获取答题卡题组、题目信息列表
        
        Args:
            study_session_id: 学习会话ID
            only_wrong: 是否只获取错题，默认为false
            
        Returns:
            requests.Response: 响应对象，包含题组和题目列表
        """
        url = '/study-api/study_session/answer_sheet/question_groups'
        params = {
            'studySessionId': study_session_id,
            'onlyWrong': only_wrong
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_answer_sheet_question_group_detail(self, question_id: str, study_session_id: int,
                                              other_question_ids: Optional[str] = None,
                                              **kwargs) -> requests.Response:
        """
        获取题目以及作答详情
        
        Args:
            question_id: 主题目ID
            study_session_id: 学习会话ID
            other_question_ids: 其他题目ID，多个ID用逗号分隔（可选）
            
        Returns:
            requests.Response: 响应对象，包含题目详情和作答记录
        """
        url = '/study-api/study_session/answer_sheet/question_group_detail'
        params = {
            'questionId': question_id,
            'studySessionId': study_session_id
        }
        if other_question_ids is not None:
            params['otherQuestionIds'] = other_question_ids  # type: ignore
        return self.client.get(url, params=params)
    
    @api_method()
    def submit_answer_sheet(self, data: Dict[str, Any], **kwargs) -> requests.Response:
        """
        提交单个题目的答案或自评结果
        
        Args:
            data: 请求数据，参考 SheetSubmitRequestDTO schema
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/study_session/answer_sheet/submit'
        return self.client.post(url, json=data)
    
    @api_method()
    def submit_all_answer_sheet(self, study_session_id: int, **kwargs) -> requests.Response:
        """
        提交整个答题卡任务
        
        Args:
            study_session_id: 会话ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/study_session/answer_sheet/submit/all'
        data = {"studySessionId": study_session_id}
        return self.client.post(url, json=data)
    
    # ==================== Study相关接口 ====================
    
    @api_method()
    def get_mastery_three(self, user_id: str, knowledge_point_id: str,
                         **kwargs) -> requests.Response:
        """
        用户题目增减量
        
        Args:
            user_id: 用户ID
            knowledge_point_id: 知识点ID
            
        Returns:
            requests.Response: 响应对象，包含掌握度信息
        """
        url = '/study-api/api/v1/study/mastery/three'
        params = {
            'userId': user_id,
            'knowledgePointId': knowledge_point_id
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def batch_get_mastery_three(self, user_id: int, knowledge_point_ids: List[int],
                               **kwargs) -> requests.Response:
        """
        批量3个掌握度
        
        Args:
            user_id: 用户ID
            knowledge_point_ids: 知识点ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study/mastery/batch-three'
        data = {
            "userId": user_id,
            "knowledgePointIds": knowledge_point_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def calculate_book_weak_knowledges(self, class_id: int, textbook_id: int,
                                      user_id: int, **kwargs) -> requests.Response:
        """
        运营后台计算
        
        Args:
            class_id: 班级ID
            textbook_id: 教材ID
            user_id: 用户ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/subjectPage/bookWeakKnowledges'
        params = {
            'classId': class_id,
            'textbookId': textbook_id,
            'userId': user_id
        }
        data = {
            "classId": class_id,
            "textbookId": textbook_id,
            "userId": user_id
        }
        return self.client.post(url, params=params, json=data)
    
    @api_method()
    def set_learning_goal(self, user_id: int, goal_type: str, target_progress: float,
                         subject_ids: List[int], **kwargs) -> requests.Response:
        """
        设置学习目标
        
        Args:
            user_id: 用户唯一标识ID
            goal_type: 目标类型
            target_progress: 目标进度（0-1）
            subject_ids: 学科ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study/goal'
        data = {
            "userId": user_id,
            "goalType": goal_type,
            "targetProgress": target_progress,
            "subjectIds": subject_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_learning_recommendations(self, user_id: int, page: int = 1, page_size: int = 10,
                                    sort_by: str = 'priority', order: str = 'asc',
                                    **kwargs) -> requests.Response:
        """
        获取学习建议
        
        Args:
            user_id: 用户ID
            page: 页码，从1开始
            page_size: 每页数量
            sort_by: 排序字段（priority/currentProgress/gapRatio）
            order: 排序方式（asc/desc）
            
        Returns:
            requests.Response: 响应对象，包含学习建议列表
        """
        url = '/study-api/api/v1/study/recommendations'
        params = {
            'userId': user_id,
            'page': page,
            'pageSize': page_size,
            'sortBy': sort_by,
            'order': order
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def complete_task(self, user_id: int, task_id: str, course_id: int,
                     completion_status: str, **kwargs) -> requests.Response:
        """
        完成学习任务
        
        Args:
            user_id: 用户ID
            task_id: 任务ID
            course_id: 课程ID
            completion_status: 完成状态（completed/partially_completed/failed）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study/task/complete'
        data = {
            "userId": user_id,
            "taskId": task_id,
            "courseId": course_id,
            "completionStatus": completion_status
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_wrong_questions(self, page: int = 1, page_size: int = 20,
                           add_method: Optional[int] = None, subject_id: Optional[int] = None,
                           **kwargs) -> requests.Response:
        """
        获取学生错题本
        
        Args:
            page: 页码（从1开始）
            page_size: 每页数量
            add_method: 添加方式筛选 (1:自动添加, 2:手动添加)（可选）
            subject_id: 科目ID（可选）
            
        Returns:
            requests.Response: 响应对象，包含错题列表
        """
        url = '/study-api/api/v1/study/wrong_questions'
        params = {'page': page, 'pageSize': page_size}
        if add_method is not None:
            params['addMethod'] = add_method
        if subject_id is not None:
            params['subjectId'] = subject_id
        return self.client.get(url, params=params)
    
    @api_method()
    def delete_wrong_questions(self, question_ids: str, **kwargs) -> requests.Response:
        """
        从错题本删除错题
        
        Args:
            question_ids: 错题记录ID列表，多个ID用逗号分隔
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study/wrong_questions'
        params = {'questionIds': question_ids}
        return self.client.delete(url, params=params)
    
    @api_method()
    def add_wrong_question_manual(self, subject_id: int, question_id: str,
                                 error_reason_tags: List[str], notes: Optional[str] = None,
                                 **kwargs) -> requests.Response:
        """
        手动添加错题到错题本
        
        Args:
            subject_id: 科目ID
            question_id: 题目ID
            error_reason_tags: 错因标签
            notes: 学生备注（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study/wrong_question/add'
        data = {
            "subjectId": subject_id,
            "questionId": question_id,
            "errorReasonTags": error_reason_tags
        }
        if notes is not None:
            data["notes"] = notes
        return self.client.post(url, json=data)
    
    @api_method()
    def check_answer_picture(self, picture_urls: List[str], study_session_id: int,
                            question_id: str, **kwargs) -> requests.Response:
        """
        答题上传图片异常检测
        
        Args:
            picture_urls: 图片URL列表
            study_session_id: 学习会话ID
            question_id: 题目ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study_session/answer/picture/check'
        data = {
            "pictureUrls": picture_urls,
            "studySessionId": study_session_id,
            "questionId": question_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def submit_answer_record(self, data: Dict[str, Any], **kwargs) -> requests.Response:
        """
        提交答题记录（测试）
        
        Args:
            data: 请求数据，参考 SubmitAnswerRecordRequest schema
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study/answer-record'
        return self.client.post(url, json=data)
    
    @api_method()
    def submit_study_answer(self, lesson_id: int, widget_index: int, question_id: str,
                           answer: str, knowledge_id: int, **kwargs) -> requests.Response:
        """
        答题结果（废弃）
        
        Args:
            lesson_id: 课程id
            widget_index: 组件下标
            question_id: 习题id
            answer: 答案
            knowledge_id: 知识点
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study/answer'
        data = {
            "lessonId": lesson_id,
            "widgetIndex": widget_index,
            "questionId": question_id,
            "answer": answer,
            "knowledgeId": knowledge_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_question_history(self, lesson_id: int, knowledge_id: int,
                            **kwargs) -> requests.Response:
        """
        答题历史（废弃）
        
        Args:
            lesson_id: 课程id
            knowledge_id: 知识点
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study/question/history'
        data = {
            "lessonId": lesson_id,
            "knowledgeId": knowledge_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_next_study_question(self, lesson_id: int, widget_index: int, knowledge_id: int,
                               **kwargs) -> requests.Response:
        """
        推题（废弃）
        
        Args:
            lesson_id: 课程id
            widget_index: 组件下标
            knowledge_id: 知识点
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/study/question/next'
        data = {
            "lessonId": lesson_id,
            "widgetIndex": widget_index,
            "knowledgeId": knowledge_id
        }
        return self.client.post(url, json=data)
    
    # ==================== Task相关接口 ====================
    
    @api_method()
    def report_resource_task(self, task_id: int, resource_id: str, duration: int,
                            progress: int, **kwargs) -> requests.Response:
        """
        资源任务上报
        
        Args:
            task_id: 任务ID
            resource_id: 资源id
            duration: 时长
            progress: 进度（0~100）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/task/resource/report'
        data = {
            "taskId": task_id,
            "resourceId": resource_id,
            "duration": duration,
            "progress": progress
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def increment_resource_task_duration(self, task_id: int, resource_id: str,
                                        duration: int, **kwargs) -> requests.Response:
        """
        累计资源任务时长
        
        Args:
            task_id: 任务ID
            resource_id: 资源id
            duration: 时长
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/task/resource/increment/duration'
        data = {
            "taskId": task_id,
            "resourceId": resource_id,
            "duration": duration
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def complete_resource_task(self, task_id: int, resource_ids: List[str],
                              **kwargs) -> requests.Response:
        """
        完成任务
        
        Args:
            task_id: 任务ID
            resource_ids: 资源id数组
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/task/resource/complete'
        data = {
            "taskId": task_id,
            "resourceIds": resource_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_resource_task_info(self, task_id: Optional[int] = None,
                              **kwargs) -> requests.Response:
        """
        资源任务详情
        
        Args:
            task_id: 任务ID（可选）
            
        Returns:
            requests.Response: 响应对象，包含任务详情
        """
        url = '/study-api/api/v1/task/resource/info'
        params = {}
        if task_id is not None:
            params['taskId'] = task_id
        return self.client.get(url, params=params)
    
    @api_method()
    def preview_resource(self, resource_id: Optional[str] = None, task_id: Optional[int] = None,
                        **kwargs) -> requests.Response:
        """
        预览资源
        
        Args:
            resource_id: 资源ID（可选）
            task_id: 任务ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/task/resource/preview'
        params = {}
        if resource_id is not None:
            params['resourceId'] = resource_id  # type: ignore
        if task_id is not None:
            params['taskId'] = task_id
        return self.client.get(url, params=params)
    
    @api_method()
    def refresh_preview_token(self, access_token: str, refresh_token: str, task_id: int,
                             **kwargs) -> requests.Response:
        """
        刷新token
        
        Args:
            access_token: 访问令牌
            refresh_token: 刷新令牌
            task_id: 任务ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/task/resource/preview/refresh/token'
        data = {
            "accessToken": access_token,
            "refreshToken": refresh_token,
            "taskId": task_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_task_history(self, class_id: Optional[int] = None, subject_id: Optional[int] = None,
                        page: Optional[int] = None, page_size: Optional[int] = None,
                        assign_time: Optional[int] = None, task_process: Optional[int] = None,
                        task_type: Optional[int] = None, **kwargs) -> requests.Response:
        """
        查询任务历史
        
        Args:
            class_id: 班级ID（可选）
            subject_id: 学科ID（可选）
            page: 页码（可选）
            page_size: 每页数量（可选）
            assign_time: 分配时间（可选）
            task_process: 任务进度（可选）
            task_type: 任务类型（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/task/taskHistory'
        params = {}
        if class_id is not None:
            params['classId'] = class_id
        if subject_id is not None:
            params['subjectId'] = subject_id
        if page is not None:
            params['page'] = page
        if page_size is not None:
            params['pageSize'] = page_size
        if assign_time is not None:
            params['assignTime'] = assign_time
        if task_process is not None:
            params['taskProcess'] = task_process
        if task_type is not None:
            params['taskType'] = task_type
        return self.client.get(url, params=params)
    
    @api_method()
    def get_unfinished_tasks(self, class_id: Optional[int] = None, subject_id: Optional[int] = None,
                            page: Optional[int] = None, page_size: Optional[int] = None,
                            **kwargs) -> requests.Response:
        """
        查询未完成的任务
        
        Args:
            class_id: 班级ID（可选）
            subject_id: 学科ID（可选）
            page: 页码（可选）
            page_size: 每页数量（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/task/unfinishedTasks'
        params = {}
        if class_id is not None:
            params['classId'] = class_id
        if subject_id is not None:
            params['subjectId'] = subject_id
        if page is not None:
            params['page'] = page
        if page_size is not None:
            params['pageSize'] = page_size
        return self.client.get(url, params=params)
    
    @api_method()
    def get_task_detail(self, task_id: Optional[int] = None, subject_id: Optional[int] = None,
                       **kwargs) -> requests.Response:
        """
        查询单个任务详情
        
        Args:
            task_id: 任务ID（可选）
            subject_id: 学科ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/task/detail'
        params = {}
        if task_id is not None:
            params['taskId'] = task_id
        if subject_id is not None:
            params['subjectId'] = subject_id
        return self.client.get(url, params=params)
    
    # ==================== 其他接口 ====================
    
    @api_method()
    def handle_study_interaction(self, data: Dict[str, Any], **kwargs) -> requests.Response:
        """
        学习交互操作
        
        Args:
            data: 请求数据，参考 InteractionRequest schema
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/study/interaction'
        return self.client.post(url, json=data)
    
    @api_method()
    def get_oss_token(self, file_name: str, **kwargs) -> requests.Response:
        """
        获取oss Token
        
        Args:
            file_name: 文件名
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/common/oss/token'
        params = {'fileName': file_name}
        return self.client.get(url, params=params)
    
    @api_method()
    def get_sts_token(self, **kwargs) -> requests.Response:
        """
        获取sts Token
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/common/sts/token'
        return self.client.get(url)
    
    @api_method()
    def debug_reset_session(self, student_id: Optional[int] = None,
                           study_session_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        重置会话状态（调试接口，只能在非生产环境使用）
        
        Args:
            student_id: 学生ID（可选）
            study_session_id: 学习会话ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/debug/reset_session'
        params = {}
        if student_id is not None:
            params['studentId'] = student_id
        if study_session_id is not None:
            params['studySessionId'] = study_session_id
        return self.client.post(url, params=params)
    
    @api_method()
    def query_student_question(self, student_id: Optional[int] = None,
                              question_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        查询题目的最新作答
        
        Args:
            student_id: 学生ID（可选）
            question_id: 题目ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/internal/data_query/student_question'
        params = {}
        if student_id is not None:
            params['studentId'] = student_id
        if question_id is not None:
            params['questionId'] = question_id
        return self.client.get(url, params=params)
    
    @api_method()
    def report_learning_behavior_report(self, behavior_data: List[Dict[str, Any]],
                                device_info: Dict[str, str], student_info: Dict[str, Any],
                                **kwargs) -> requests.Response:
        """
        上报学习行为统计
        
        Args:
            behavior_data: 行为数据列表
            device_info: 设备信息，包含 appVersion, networkType
            student_info: 学生信息，包含 classId, schoolId, studentId, subject, classroomId, studentName
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/api/v1/internal/learning-statistics/behavior-report'
        data = {
            "behaviorData": behavior_data,
            "deviceInfo": device_info,
            "studentInfo": student_info
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def healthz(self, **kwargs) -> requests.Response:
        """
        健康检查
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/healthz'
        return self.client.get(url)
    
    @api_method()
    def metric(self, **kwargs) -> requests.Response:
        """
        指标监控
        
        Returns:
            requests.Response: 响应对象
        """
        url = '/study-api/metric'
        return self.client.get(url)


    # ==================== 学习工具和推荐接口 ====================
    
    @api_method()
    def get_study_tools(self, **kwargs) -> requests.Response:
        """
        获取学习工具
        
        Returns:
            requests.Response: 响应对象，包含可见工具和更多工具列表
        """
        url = '/student-skeleton-api/api/v1/study/tools'
        return self.client.get(url)
    
    @api_method()
    def get_study_recommendation(self, **kwargs) -> requests.Response:
        """
        获取学习建议
        
        Returns:
            requests.Response: 响应对象，包含学习建议信息
        """
        url = '/student-skeleton-api/api/v1/study/recommendation'
        return self.client.get(url)
    
    # ==================== 学科卡片接口 ====================
    
    @api_method()
    def get_subjects_cards(self, grade: Optional[int] = None, school_id: Optional[int] = None,
                          class_subject_type: Optional[int] = None, phase: Optional[int] = None,
                          **kwargs) -> requests.Response:
        """
        获取学科卡片列表
        
        Args:
            grade: 年级（可选）
            school_id: 学校ID（可选）
            class_subject_type: 班级学科类型（可选）
            phase: 学段（可选）
            
        Returns:
            requests.Response: 响应对象，包含学科卡片列表
        """
        url = '/student-skeleton-api/api/v1/subjects/cards'
        params = {}
        if grade is not None:
            params['grade'] = grade
        if school_id is not None:
            params['schoolId'] = school_id
        if class_subject_type is not None:
            params['classSubjectType'] = class_subject_type
        if phase is not None:
            params['phase'] = phase
        return self.client.get(url, params=params)
    
    @api_method()
    def get_subject_one_card(self, grade: Optional[int] = None, school_id: Optional[int] = None,
                            class_subject_type: Optional[int] = None, phase: Optional[int] = None,
                            subject_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取单个学科卡片
        
        Args:
            grade: 年级（可选）
            school_id: 学校ID（可选）
            class_subject_type: 班级学科类型（可选）
            phase: 学段（可选）
            subject_id: 学科ID（可选）
            
        Returns:
            requests.Response: 响应对象，包含学科卡片详情
        """
        url = '/student-skeleton-api/api/v1/subjects/oneCard'
        params = {}
        if grade is not None:
            params['grade'] = grade
        if school_id is not None:
            params['schoolId'] = school_id
        if class_subject_type is not None:
            params['classSubjectType'] = class_subject_type
        if phase is not None:
            params['phase'] = phase
        if subject_id is not None:
            params['subjectId'] = subject_id
        return self.client.get(url, params=params)
    
    # ==================== 日程管理接口 ====================
    
    @api_method()
    def get_schedule_list(self, school_id: Optional[int] = None, school_year_id: Optional[int] = None,
                         semester_id: Optional[int] = None, class_id: Optional[int] = None,
                         **kwargs) -> requests.Response:
        """
        获取今天日程列表
        
        Args:
            school_id: 学校ID（可选）
            school_year_id: 学年ID（可选）
            semester_id: 学期ID（可选）
            class_id: 班级ID（可选）
            
        Returns:
            requests.Response: 响应对象，包含日程列表
        """
        url = '/student-skeleton-api/api/v1/schedule/list'
        params = {}
        if school_id is not None:
            params['schoolId'] = school_id
        if school_year_id is not None:
            params['schoolYearId'] = school_year_id
        if semester_id is not None:
            params['semesterId'] = semester_id
        if class_id is not None:
            params['classId'] = class_id
        return self.client.get(url, params=params)
    
    @api_method()
    def create_schedule(self, schedule_title: str, schedule_deadline: int, **kwargs) -> requests.Response:
        """
        添加日程
        
        Args:
            schedule_title: 日程标题
            schedule_deadline: 日程截止时间
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/schedule/create'
        data = {
            "scheduleTitle": schedule_title,
            "scheduleDeadline": schedule_deadline
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def update_schedule(self, schedule_id: int, schedule_title: Optional[str] = None,
                       schedule_deadline: Optional[int] = None, **kwargs) -> requests.Response:
        """
        修改日程
        
        Args:
            schedule_id: 日程ID
            schedule_title: 日程标题（可选）
            schedule_deadline: 日程截止时间（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/schedule/update'
        data = {"scheduleId": schedule_id}
        if schedule_title is not None:
            data["scheduleTitle"] = schedule_title  # type: ignore
        if schedule_deadline is not None:
            data["scheduleDeadline"] = schedule_deadline  # type: ignore
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_schedule(self, schedule_id: int, **kwargs) -> requests.Response:
        """
        删除日程
        
        Args:
            schedule_id: 日程ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/schedule/delete'
        data = {"scheduleId": schedule_id}
        return self.client.post(url, json=data)
    
    @api_method()
    def get_schedule_weekly(self, school_id: int, school_year_id: int, semester_id: int,
                           class_id: int, week_first_day: int, **kwargs) -> requests.Response:
        """
        获取课程表
        
        Args:
            school_id: 学校ID
            school_year_id: 学年ID
            semester_id: 学期ID
            class_id: 班级ID
            week_first_day: 周一时间戳
            
        Returns:
            requests.Response: 响应对象，包含课程表信息
        """
        url = '/student-skeleton-api/api/v1/schedule/weekly'
        data = {
            "schoolId": school_id,
            "schoolYearId": school_year_id,
            "semesterId": semester_id,
            "classId": class_id,
            "weekFirstDay": week_first_day
        }
        return self.client.post(url, json=data)
    
    # ==================== 天气接口 ====================
    
    @api_method()
    def get_weather_forecast15days(self, city_name: Optional[str] = None, **kwargs) -> requests.Response:
        """
        获取天气预报（15天）
        
        Args:
            city_name: 城市名称（可选）
            
        Returns:
            requests.Response: 响应对象，包含15天天气预报
        """
        url = '/student-skeleton-api/api/v1/weather/forecast15days'
        params = {}
        if city_name is not None:
            params['cityName'] = city_name  # type: ignore
        return self.client.get(url, params=params)
    
    @api_method()
    def get_weather_forecast24hours(self, city_name: Optional[str] = None, **kwargs) -> requests.Response:
        """
        24小时天气预报
        
        Args:
            city_name: 城市名称（可选）
            
        Returns:
            requests.Response: 响应对象，包含24小时天气预报
        """
        url = '/student-skeleton-api/api/v1/weather/forecast24hours'
        params = {}
        if city_name is not None:
            params['cityName'] = city_name  # type: ignore
        return self.client.get(url, params=params)
    
    # ==================== 战队接口 ====================
    
    @api_method()
    def create_team(self, team_name: str, class_id: int, team_avatar: str, max_members: int,
                   remark: str, team_status: int, team_type: int, member_ids: List[int],
                   **kwargs) -> requests.Response:
        """
        创建战队
        
        Args:
            team_name: 战队名称
            class_id: 班级ID
            team_avatar: 战队头像
            max_members: 最大成员数
            remark: 备注
            team_status: 战队状态
            team_type: 战队类型
            member_ids: 成员ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/team/create'
        data = {
            "teamName": team_name,
            "classId": class_id,
            "teamAvatar": team_avatar,
            "maxMembers": max_members,
            "remark": remark,
            "teamStatus": team_status,
            "teamType": team_type,
            "memberIds": member_ids
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_my_team_detail(self, class_id: int, current_time: int, **kwargs) -> requests.Response:
        """
        获取我的战队详情
        
        Args:
            class_id: 班级ID
            current_time: 当前时间戳（秒）
            
        Returns:
            requests.Response: 响应对象，包含战队详情
        """
        url = '/student-skeleton-api/api/v1/team/getMyTeamDetail'
        params = {
            'classId': class_id,
            'currentTime': current_time
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_team_members_latest_growth(self, team_id: int, page: int, page_size: int,
                                      **kwargs) -> requests.Response:
        """
        获取我的战队成员最新贡献
        
        Args:
            team_id: 战队ID
            page: 页码
            page_size: 每页数量
            
        Returns:
            requests.Response: 响应对象，包含成员最新贡献
        """
        url = '/student-skeleton-api/api/v1/team/getMembersLatestGrowth'
        params = {
            'teamId': team_id,
            'page': page,
            'pageSize': page_size
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def add_team_score(self, member_id: int, class_id: int, score: int, **kwargs) -> requests.Response:
        """
        给战队加总分（测试用）
        
        Args:
            member_id: 成员ID
            class_id: 班级ID
            score: 分数
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/team/addScore'
        data = {
            "memberId": member_id,
            "classId": class_id,
            "score": score
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_team_rank(self, class_id: int, season_type: int, **kwargs) -> requests.Response:
        """
        获取我的战队排名
        
        Args:
            class_id: 班级ID
            season_type: 赛季类型，1:上一个赛季, 2:当前赛季, 3:下个赛季
            
        Returns:
            requests.Response: 响应对象，包含战队排名
        """
        url = '/student-skeleton-api/api/v1/team/rank'
        params = {
            'classId': class_id,
            'seasonType': season_type
        }
        return self.client.get(url, params=params)
    
    # ==================== 消息接口 ====================
    
    @api_method()
    def send_message(self, to_uid: int, title: str, content: str, msg_type: str,
                    schema: str, from_uid: Optional[int] = None, **kwargs) -> requests.Response:
        """
        发送站内信
        
        Args:
            to_uid: 收件人ID
            title: 标题
            content: 内容
            msg_type: 消息类型
            schema: 跳转字段
            from_uid: 发件人ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/message/send'
        data = {
            "toUid": to_uid,
            "title": title,
            "content": content,
            "type": msg_type,
            "schema": schema
        }
        if from_uid is not None:
            data["fromUid"] = from_uid
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_message(self, ids: str, **kwargs) -> requests.Response:
        """
        删除站内信
        
        Args:
            ids: 消息ID列表，逗号分隔
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/message/delete'
        data = {"ids": ids}
        return self.client.post(url, json=data)
    
    @api_method()
    def clear_message(self, ids: List[int], **kwargs) -> requests.Response:
        """
        设置站内信已读
        
        Args:
            ids: 消息ID列表
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/message/clear'
        data = {"ids": ids}
        return self.client.post(url, json=data)
    
    @api_method()
    def get_message_unread_count(self, **kwargs) -> requests.Response:
        """
        未读站内信数量
        
        Returns:
            requests.Response: 响应对象，包含未读消息数量
        """
        url = '/student-skeleton-api/api/v1/message/unreadCount'
        return self.client.get(url)
    
    @api_method()
    def list_messages(self, page: int = 1, page_size: int = 20, **kwargs) -> requests.Response:
        """
        查询站内信列表
        
        Args:
            page: 页码
            page_size: 每页数量
            
        Returns:
            requests.Response: 响应对象，包含站内信列表
        """
        url = '/student-skeleton-api/api/v1/message/listMessage'
        params = {
            'page': page,
            'pageSize': page_size
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_message_unread_count_v2(self, **kwargs) -> requests.Response:
        """
        未读站内信数量V2
        
        Returns:
            requests.Response: 响应对象，包含系统消息和互动消息的未读数量
        """
        url = '/student-skeleton-api/api/v1/message/unreadCountV2'
        return self.client.get(url)
    
    @api_method()
    def list_messages_v2(self, page: int = 1, page_size: int = 20, type_val: Optional[str] = None,
                        **kwargs) -> requests.Response:
        """
        查询站内信列表V2
        
        Args:
            page: 页码
            page_size: 每页数量
            type_val: 消息类型（system/interactive）（可选）
            
        Returns:
            requests.Response: 响应对象，包含站内信列表
        """
        url = '/student-skeleton-api/api/v1/message/listMessageV2'
        params = {
            'page': page,
            'pageSize': page_size
        }
        if type_val is not None:
            params['typeVal'] = type_val  # type: ignore
        return self.client.get(url, params=params)
    
    # ==================== 能量接口 ====================
    
    @api_method()
    def get_growth_today(self, team_id: int, **kwargs) -> requests.Response:
        """
        今日能量明细
        
        Args:
            team_id: 战队ID
            
        Returns:
            requests.Response: 响应对象，包含今日能量详情
        """
        url = '/student-skeleton-api/api/v1/growth/today'
        params = {'teamId': team_id}
        return self.client.get(url, params=params)
    
    @api_method()
    def get_growth_monthly(self, month: Optional[str] = None, page: int = 1, page_size: int = 10,
                          grade: Optional[int] = None, **kwargs) -> requests.Response:
        """
        按月查询用户能量值明细
        
        Args:
            month: 月份，格式：YYYY-MM（可选）
            page: 页码（可选）
            page_size: 每页数量（可选）
            grade: 年级（可选）
            
        Returns:
            requests.Response: 响应对象，包含月度能量明细
        """
        url = '/student-skeleton-api/api/v1/growth/monthly'
        params = {
            'page': page,
            'pageSize': page_size
        }
        if month is not None:
            params['month'] = month  # type: ignore
        if grade is not None:
            params['grade'] = grade
        return self.client.get(url, params=params)
    
    @api_method()
    def add_growth(self, org_id: int, class_id: int, user_id: int, task_id: int,
                  task_name: str, task_type: int, count: int, task_start_time: int,
                  task_end_time: int, remark: str, **kwargs) -> requests.Response:
        """
        模拟新增成长值
        
        Args:
            org_id: 组织ID
            class_id: 班级ID
            user_id: 用户ID
            task_id: 任务ID
            task_name: 任务名称
            task_type: 任务类型
            count: 数量
            task_start_time: 任务开始时间
            task_end_time: 任务结束时间
            remark: 备注
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/growth/add'
        data = {
            "org_id": org_id,
            "class_id": class_id,
            "user_id": user_id,
            "task_id": task_id,
            "task_name": task_name,
            "task_type": task_type,
            "count": count,
            "task_start_time": task_start_time,
            "task_end_time": task_end_time,
            "remark": remark
        }
        return self.client.post(url, json=data)
    
    # ==================== 评论接口 ====================
    
    @api_method()
    def add_comment(self, obj_id: int, obj_type: int, subject_id: int, knowledge_id: int,
                   app_version: str, knowledge_name: str, course_name: str, comment_content: str,
                   comment_scope: int, reference_type: int, reference_content: str,
                   reference_image: str, reference_position: Dict[str, Any], widget_index: int,
                   widget_type: str, widget_name: str, reference_id: int,
                   reference_position_md5: str, lesson_id: int, study_content: str,
                   **kwargs) -> requests.Response:
        """
        用户发布评论
        
        Args:
            obj_id: 对象ID（课程ID）
            obj_type: 对象类型（100代表课程）
            subject_id: 学科ID
            knowledge_id: 知识点ID
            app_version: APP版本
            knowledge_name: 知识点名称
            course_name: 课程名称
            comment_content: 评论内容
            comment_scope: 发布范围（1=本班, 2=年级, 3=本校, 4=公开）
            reference_type: 引用类型（1:文本, 2:图片, 3:文本加图片）
            reference_content: 引用内容
            reference_image: 图片链接
            reference_position: 定位信息
            widget_index: 组件下标
            widget_type: 组件类型
            widget_name: 组件名称
            reference_id: 引用内容ID
            reference_position_md5: 定位MD5值
            lesson_id: 课程ID
            study_content: 学习内容
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/comments/add'
        data = {
            "objId": obj_id,
            "objType": obj_type,
            "subjectId": subject_id,
            "knowledgeId": knowledge_id,
            "appVersion": app_version,
            "knowledgeName": knowledge_name,
            "courseName": course_name,
            "commentContent": comment_content,
            "commentScope": comment_scope,
            "referenceType": reference_type,
            "referenceContent": reference_content,
            "referenceImage": reference_image,
            "referencePosition": reference_position,
            "widgetIndex": widget_index,
            "widgetType": widget_type,
            "widgetName": widget_name,
            "referenceId": reference_id,
            "referencePositionMd5": reference_position_md5,
            "lessonID": lesson_id,
            "studyContent": study_content
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def delete_comment(self, comment_id: int, **kwargs) -> requests.Response:
        """
        删除评论
        
        Args:
            comment_id: 评论ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/comments/delete'
        data = {"commentId": comment_id}
        return self.client.post(url, json=data)
    
    @api_method()
    def reply_comment(self, comment_id: int, comment_content: str, comment_scope: int = 4,
                     study_type: Optional[int] = None, text_book_id: Optional[int] = None,
                     question_set_id: Optional[int] = None, study_session_id: Optional[int] = None,
                     lesson_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        回复评论
        
        Args:
            comment_id: 评论ID
            comment_content: 回复内容
            comment_scope: 发布范围（默认4=公开）
            study_type: 学习类型（可选）
            text_book_id: 教材ID（可选）
            question_set_id: 题集ID（可选）
            study_session_id: 学习会话ID（可选）
            lesson_id: 课程ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/comments/reply'
        data = {
            "commentId": comment_id,
            "commentContent": comment_content,
            "commentScope": comment_scope
        }
        if study_type is not None:
            data["studyType"] = study_type
        if text_book_id is not None:
            data["textBookId"] = text_book_id
        if question_set_id is not None:
            data["questionSetId"] = question_set_id
        if study_session_id is not None:
            data["studySessionId"] = study_session_id
        if lesson_id is not None:
            data["lessonId"] = lesson_id
        return self.client.post(url, json=data)
    
    @api_method()
    def like_comment(self, comment_id: int, obj_id: int, obj_type: int,
                    study_type: Optional[int] = None, text_book_id: Optional[int] = None,
                    question_set_id: Optional[int] = None, study_session_id: Optional[int] = None,
                    lesson_id: Optional[int] = None, **kwargs) -> requests.Response:
        """
        评论点赞/取消点赞
        
        Args:
            comment_id: 评论ID
            obj_id: 对象ID
            obj_type: 对象类型
            study_type: 学习类型（可选）
            text_book_id: 教材ID（可选）
            question_set_id: 题集ID（可选）
            study_session_id: 学习会话ID（可选）
            lesson_id: 课程ID（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/comments/like'
        data = {
            "commentId": comment_id,
            "objId": obj_id,
            "objType": obj_type
        }
        if study_type is not None:
            data["studyType"] = study_type
        if text_book_id is not None:
            data["textBookId"] = text_book_id
        if question_set_id is not None:
            data["questionSetId"] = question_set_id
        if study_session_id is not None:
            data["studySessionId"] = study_session_id
        if lesson_id is not None:
            data["lessonId"] = lesson_id
        return self.client.post(url, json=data)
    
    @api_method()
    def list_comments(self, obj_id: int, obj_type: int, page: int, page_size: int,
                     reference_id: str, base_time: int, **kwargs) -> requests.Response:
        """
        获取一级评论列表
        
        Args:
            obj_id: 对象ID
            obj_type: 对象类型
            page: 页码
            page_size: 每页数量
            reference_id: 引用内容ID列表（逗号分隔）
            base_time: 基准时间戳
            
        Returns:
            requests.Response: 响应对象，包含一级评论列表
        """
        url = '/student-skeleton-api/api/v1/comments/list'
        params = {
            'objId': obj_id,
            'objType': obj_type,
            'page': page,
            'pageSize': page_size,
            'referenceId': reference_id,
            'baseTime': base_time
        }
        return self.client.get(url, params=params)
    
    @api_method()
    def get_sub_comments_list(self, obj_id: int, obj_type: int, page: int, page_size: int,
                             comment_root_id: int, base_time: Optional[int] = None,
                             **kwargs) -> requests.Response:
        """
        获取二级评论列表
        
        Args:
            obj_id: 对象ID
            obj_type: 对象类型
            page: 页码
            page_size: 每页数量
            comment_root_id: 根评论ID
            base_time: 当前时间戳（可选）
            
        Returns:
            requests.Response: 响应对象，包含二级评论列表
        """
        url = '/student-skeleton-api/api/v1/comments/sub-list'
        params = {
            'objId': obj_id,
            'objType': obj_type,
            'page': page,
            'pageSize': page_size,
            'commentRootId': comment_root_id
        }
        if base_time is not None:
            params['baseTime'] = base_time
        return self.client.get(url, params=params)
    
    @api_method()
    def get_references_list(self, obj_id: int, obj_type: int, page: int, page_size: int,
                           **kwargs) -> requests.Response:
        """
        获取引用内容列表
        
        Args:
            obj_id: 对象ID
            obj_type: 对象类型
            page: 页码
            page_size: 每页数量
            
        Returns:
            requests.Response: 响应对象，包含引用内容列表
        """
        url = '/student-skeleton-api/api/v1/references/list'
        params = {
            'objId': obj_id,
            'objType': obj_type,
            'page': page,
            'pageSize': page_size
        }
        return self.client.get(url, params=params)
    
    # ==================== 运营后台评论管理接口 ====================
    
    @api_method()
    def admin_list_comments(self, page: int, page_size: int, user_id: Optional[int] = None,
                           content: Optional[str] = None, status: Optional[int] = None,
                           llm_score: Optional[int] = None, is_teacher_recommended: Optional[int] = None,
                           **kwargs) -> requests.Response:
        """
        获取评论列表（运营后台用）
        
        Args:
            page: 页码
            page_size: 每页数量
            user_id: 用户ID筛选（可选）
            content: 评论内容关键词搜索（可选）
            status: 评论状态筛选（可选）
            llm_score: LLM评分筛选（可选）
            is_teacher_recommended: 是否教师推荐筛选（可选）
            
        Returns:
            requests.Response: 响应对象，包含评论列表
        """
        url = '/student-skeleton-api/api/v1/admin/comments/list'
        data = {
            "page": page,
            "pageSize": page_size
        }
        if user_id is not None:
            data["userId"] = user_id
        if content is not None:
            data["content"] = content  # type: ignore
        if status is not None:
            data["status"] = status
        if llm_score is not None:
            data["llmScore"] = llm_score
        if is_teacher_recommended is not None:
            data["isTeacherRecommended"] = is_teacher_recommended
        return self.client.post(url, json=data)
    
    @api_method()
    def admin_update_comment_status(self, comment_id: int, status: Optional[int] = None,
                                   llm_score: Optional[int] = None, **kwargs) -> requests.Response:
        """
        修改评论状态接口（运营后台用）
        
        Args:
            comment_id: 评论ID
            status: 评论状态（1=仅自己可见, 2=问题反馈, 3=正常, -1=删除）（可选）
            llm_score: LLM打分，范围0到3（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/admin/comment/status'
        data = {"commentId": comment_id}
        if status is not None:
            data["status"] = status  # type: ignore
        if llm_score is not None:
            data["llmScore"] = llm_score  # type: ignore
        return self.client.post(url, json=data)
    
    @api_method()
    def admin_get_comment_constants(self, **kwargs) -> requests.Response:
        """
        获取常量配置（运营后台用）
        
        Returns:
            requests.Response: 响应对象，包含常量配置
        """
        url = '/student-skeleton-api/api/v1/admin/comment/constants'
        return self.client.get(url)
    
    # ==================== 赛季管理接口 ====================
    
    @api_method()
    def get_season_rules(self, timestamp: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取赛季规则配置
        
        Args:
            timestamp: 秒级时间戳（可选，不传则使用当前时间）
            
        Returns:
            requests.Response: 响应对象，包含赛季规则配置
        """
        url = '/student-skeleton-api/api/v1/team_seasons/getSeasonRules'
        params = {}
        if timestamp is not None:
            params['timestamp'] = timestamp
        return self.client.get(url, params=params)
    
    @api_method()
    def create_team_season(self, season_name: str, season_theme: str, start_time: str,
                          end_time: str, rules: str, energy_formula: str, header_image_url: str,
                          season_name_image: str, reward_config: Dict[str, Any], creater_id: int,
                          **kwargs) -> requests.Response:
        """
        创建赛季
        
        Args:
            season_name: 赛季名称
            season_theme: 赛季主题
            start_time: 开始时间（RFC3339格式）
            end_time: 结束时间（RFC3339格式）
            rules: 规则说明
            energy_formula: 能量计算公式
            header_image_url: 头图链接
            season_name_image: 赛季名称图
            reward_config: 奖励配置
            creater_id: 创建者ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/team_seasons/create'
        data = {
            "seasonName": season_name,
            "seasonTheme": season_theme,
            "startTime": start_time,
            "endTime": end_time,
            "rules": rules,
            "energyFormula": energy_formula,
            "headerImageUrl": header_image_url,
            "seasonNameImage": season_name_image,
            "rewardConfig": reward_config,
            "createrId": creater_id
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def get_all_team_seasons(self, status: Optional[int] = None, page: int = 1, limit: int = 10,
                            include_deleted: bool = False, **kwargs) -> requests.Response:
        """
        获取所有赛季
        
        Args:
            status: 筛选特定状态（可选）
            page: 页码，默认1（可选）
            limit: 每页数量，默认10，最大100（可选）
            include_deleted: 是否包含已删除，默认false（可选）
            
        Returns:
            requests.Response: 响应对象，包含赛季列表
        """
        url = '/student-skeleton-api/api/v1/team_seasons/getAll'
        params = {
            'page': page,
            'limit': limit,
            'includeDeleted': include_deleted
        }
        if status is not None:
            params['status'] = status
        return self.client.get(url, params=params)
    
    @api_method()
    def get_season_by_time(self, timestamp: Optional[int] = None, **kwargs) -> requests.Response:
        """
        获取指定时间所属赛季
        
        Args:
            timestamp: 秒级时间戳（可选，不传则使用当前时间）
            
        Returns:
            requests.Response: 响应对象，包含赛季信息
        """
        url = '/student-skeleton-api/api/v1/team_seasons/by_time'
        params = {}
        if timestamp is not None:
            params['timestamp'] = timestamp
        return self.client.get(url, params=params)
    
    @api_method()
    def get_team_season_by_id(self, season_id: int, **kwargs) -> requests.Response:
        """
        获取赛季详情
        
        Args:
            season_id: 赛季ID
            
        Returns:
            requests.Response: 响应对象，包含赛季详细信息
        """
        url = f'/student-skeleton-api/api/v1/team_seasons/{season_id}'
        return self.client.get(url)
    
    @api_method()
    def update_team_season(self, season_id: int, updater_id: int, season_name: Optional[str] = None,
                          season_theme: Optional[str] = None, start_time: Optional[str] = None,
                          end_time: Optional[str] = None, rules: Optional[str] = None,
                          energy_formula: Optional[str] = None, header_image_url: Optional[str] = None,
                          season_name_image: Optional[str] = None, reward_config: Optional[Dict[str, Any]] = None,
                          **kwargs) -> requests.Response:
        """
        更新赛季
        
        Args:
            season_id: 赛季ID
            updater_id: 更新者ID
            season_name: 赛季名称（可选）
            season_theme: 赛季主题（可选）
            start_time: 开始时间（可选）
            end_time: 结束时间（可选）
            rules: 规则说明（可选）
            energy_formula: 能量计算公式（可选）
            header_image_url: 头图链接（可选）
            season_name_image: 赛季名称图（可选）
            reward_config: 奖励配置（可选）
            
        Returns:
            requests.Response: 响应对象
        """
        url = f'/student-skeleton-api/api/v1/team_seasons/{season_id}'
        data = {"updaterId": updater_id}
        if season_name is not None:
            data["seasonName"] = season_name  # type: ignore
        if season_theme is not None:
            data["seasonTheme"] = season_theme  # type: ignore
        if start_time is not None:
            data["startTime"] = start_time  # type: ignore
        if end_time is not None:
            data["endTime"] = end_time  # type: ignore
        if rules is not None:
            data["rules"] = rules  # type: ignore
        if energy_formula is not None:
            data["energyFormula"] = energy_formula  # type: ignore
        if header_image_url is not None:
            data["headerImageUrl"] = header_image_url  # type: ignore
        if season_name_image is not None:
            data["seasonNameImage"] = season_name_image  # type: ignore
        if reward_config is not None:
            data["rewardConfig"] = reward_config  # type: ignore
        return self.client.put(url, json=data)
    
    @api_method()
    def delete_team_season(self, season_id: int, **kwargs) -> requests.Response:
        """
        软删除赛季
        
        Args:
            season_id: 赛季ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = f'/student-skeleton-api/api/v1/team_seasons/{season_id}'
        return self.client.delete(url)
    
    @api_method()
    def mark_popup_shown(self, season_id: int, popup_type: int, **kwargs) -> requests.Response:
        """
        标记弹窗已显示
        
        Args:
            season_id: 赛季ID
            popup_type: 弹窗类型（1-开始弹窗，2-结束弹窗）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/api/v1/team_seasons/mark_popup_shown'
        data = {
            "seasonId": season_id,
            "popupType": popup_type
        }
        return self.client.post(url, json=data)
    
    # ==================== 内部测试接口 ====================
    
    @api_method()
    def xxl_job_team_grouping(self, timestamp: int, **kwargs) -> requests.Response:
        """
        定时组建战队（测试用）
        
        Args:
            timestamp: 时间戳
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/internal/api/v1/team/xxlJobTeamGrouping'
        data = {"timestamp": timestamp}
        return self.client.post(url, json=data)
    
    @api_method()
    def monitor_kafka_class_change(self, class_id: int, season_id: int, from_class_id: int,
                                   user_ids: List[int], timestamp: int, **kwargs) -> requests.Response:
        """
        实时监控战队变化（测试用）
        
        Args:
            class_id: 班级ID
            season_id: 赛季ID
            from_class_id: 来源班级ID
            user_ids: 用户ID列表
            timestamp: 时间戳
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/internal/api/v1/team/monitorKafkaClassChange'
        data = {
            "classId": class_id,
            "seasonId": season_id,
            "fromClassId": from_class_id,
            "userIds": user_ids,
            "timestamp": timestamp
        }
        return self.client.post(url, json=data)
    
    @api_method()
    def xxl_job_season_message(self, timestamp: int, **kwargs) -> requests.Response:
        """
        执行XXL Job赛季站内信任务
        
        Args:
            timestamp: 时间戳（秒）
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-skeleton-api/internal/api/v1/team_seasons/xxlJobSeasonMessage'
        data = {"timestamp": timestamp}
        return self.client.post(url, json=data)
        
    @api_method()
    def subject_page_heartbeat(self, avatar: str, class_id: int, name: str,
                              subject_id: int, user_id: int, **kwargs) -> requests.Response:
        """
        学科首页心跳接口
        
        Args:
            avatar: 用户头像URL
            class_id: 班级ID
            name: 用户名称
            subject_id: 学科ID
            user_id: 用户ID
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/student-course-entry-api/api/v1/subjectPage/heartBeat'
        data = {
            "avatar": avatar,
            "classId": class_id,
            "name": name,
            "subjectId": subject_id,
            "userId": user_id
        }
        return self.client.post(url, json=data)
        
    @api_method()
    def get_subject_page_class_events(self, class_id: int, subject_id: int, phase_id: int, **kwargs) -> requests.Response:
        """
        获取学科页面班级事件
        
        Args:
            class_id: 班级ID
            subject_id: 学科ID
            phase_id: 学段ID
            
        Returns:
            requests.Response: 响应对象，包含班级事件信息
        """
        url = '/student-course-entry-api/api/v1/subjectPage/classEvents'
        params = {
            "classId": class_id,
            "subjectId": subject_id,
            "phaseId": phase_id
        }
        return self.client.get(url, params=params)
        
    @api_method()
    def report_learning_behavior(self, behavior_data: List[Dict[str, Any]],
                                device_info: Dict[str, str],
                                student_info: Dict[str, Any], **kwargs) -> requests.Response:
        """
        上报学习行为统计（behavior-agw）
        
        Args:
            behavior_data: 行为数据列表，每项包含fromPage, toPage, timestamp等字段
            device_info: 设备信息，包含appVersion, networkType等字段
            student_info: 学生信息，包含avatarUrl, classId, schoolId等字段
            
        Returns:
            requests.Response: 响应对象
        """
        url = '/behavior-agw/api/v1/internal/learning-statistics/behavior-report'
        data = {
            "behaviorData": behavior_data,
            "deviceInfo": device_info,
            "studentInfo": student_info
        }
        
        return self.client.post(url, json=data)
        
    @api_method()
    def get_subject_page_chapter_knowledges(self, user_id: int, class_id: int, school_id: int,
                                           phase_id: int, grade_id: int, subject: int,
                                           text_book_id: int, chapter_id: int, **kwargs) -> requests.Response:
        """
        获取章节知识点
        
        Args:
            user_id: 用户ID
            class_id: 班级ID
            school_id: 学校ID
            phase_id: 学段ID
            grade_id: 年级ID
            subject: 学科ID
            text_book_id: 教材ID
            chapter_id: 章节ID
            
        Returns:
            requests.Response: 响应对象，包含章节知识点信息
        """
        url = '/student-course-entry-api/api/v2/subjectPage/chapterKnowledges'
        params = {
            "userId": user_id,
            "classId": class_id,
            "schoolId": school_id,
            "phaseId": phase_id,
            "gradeId": grade_id,
            "subject": subject,
            "textBookId": text_book_id,
            "chapterId": chapter_id
        }
        
        # 注意：实际使用时可能需要设置加密相关的请求头
        # 这里简化处理，不设置加密请求头

        headers = {
            "Host": "gw-stu.test.xiaoluxue.cn",
            "content-type": "application/json; charset=UTF-8",
            "x-encryption-request": "true",
            "x-encryption-key-id": "w1w16wf8544i52zc",
            "x-encryption-iv": "k2dIFQ+RsGHLWMrA3g0rOQod4tGw4S01s8xihAQ6O7mTA1T0ZikxCRXoFBC0FLSGwdhMwZKD3CW87bq6AM6qtrQbX7iBk45+UMvVYvmyXK3JB9iNwHayqVGffMYCg8ia3oBAkM7eTZWZYRn0D38Ll1bcMTIZCpdvs2CCnqvwYb0NfNrdpEYq6mNqo7Zc1hd0mMDW6F9+qu4AtLiYydx1COkBuh1e7G7HfL8FbXiMkLCRNXxn7mclBHMZcfQcWHNR127kKge3FP4BaFFF2ZkBP0Dxhqud73iq2V0MLJS5IML/Bag4Lz1rMg+Z7mGohz1Ci142f89xOBWh7f3uq/IcFQ==",
            "x-encryption-key": "goK0ccRvYtrqdDab5a1Um28m/0b0XPTDYL6Ty/m2PdFq5k8aUD5Yo9J1ICh08LbvMM+mQfHGcNwEthP8gNQBGI8q910oOKIQydeSHwcJuIwatB1xy2PdutN74Q/4N2LlnM67JFyYlLF+2raxG7nsOEw9JZjfVLWmhIzCW/Y/ND0VbFH+MZerc5sNmuYY6KO01lOtbJXMhgHd0zw89/QqWi3meQl404qpqMY8eZGP1Bv0z/ZfgboNa7J5B4LMLNmfKuEF2M9u6v1b0a4rYPd1tNaXPlxwkBBtACw6TTqLbEfySjcDPHz0pBI9yEN6/cBL3WNt1kHzlI51YzQokMWKDQ=="
        }
        
        return self.client.get(url, params=params, headers=headers)
        
    @api_method()
    def get_portal_material_list(self, encrypted_data: str, timestamp: int = None, **kwargs) -> requests.Response:
        """
        获取门户教材列表
        
        Args:
            encrypted_data: 加密的数据
            timestamp: 时间戳（毫秒），如果不提供则使用当前时间
            
        Returns:
            requests.Response: 响应对象，包含门户教材列表信息
        """
        url = '/student-course-entry-api/api/v2/portal/materialList'
        
        if timestamp is None:
            import time
            timestamp = int(time.time() * 1000)
            
        data = {
            "encryptedData": encrypted_data,
            "timestamp": timestamp
        }
        
        # 设置加密相关的请求头
        headers = {
            "Host": "gw-stu.test.xiaoluxue.cn",
            "content-type": "application/json; charset=UTF-8",
            "x-encryption-request": "true",
            "x-encryption-key-id": "w1w16wf8544i52zc",
            "x-encryption-iv": "k2dIFQ+RsGHLWMrA3g0rOQod4tGw4S01s8xihAQ6O7mTA1T0ZikxCRXoFBC0FLSGwdhMwZKD3CW87bq6AM6qtrQbX7iBk45+UMvVYvmyXK3JB9iNwHayqVGffMYCg8ia3oBAkM7eTZWZYRn0D38Ll1bcMTIZCpdvs2CCnqvwYb0NfNrdpEYq6mNqo7Zc1hd0mMDW6F9+qu4AtLiYydx1COkBuh1e7G7HfL8FbXiMkLCRNXxn7mclBHMZcfQcWHNR127kKge3FP4BaFFF2ZkBP0Dxhqud73iq2V0MLJS5IML/Bag4Lz1rMg+Z7mGohz1Ci142f89xOBWh7f3uq/IcFQ==",
            "x-encryption-key": "goK0ccRvYtrqdDab5a1Um28m/0b0XPTDYL6Ty/m2PdFq5k8aUD5Yo9J1ICh08LbvMM+mQfHGcNwEthP8gNQBGI8q910oOKIQydeSHwcJuIwatB1xy2PdutN74Q/4N2LlnM67JFyYlLF+2raxG7nsOEw9JZjfVLWmhIzCW/Y/ND0VbFH+MZerc5sNmuYY6KO01lOtbJXMhgHd0zw89/QqWi3meQl404qpqMY8eZGP1Bv0z/ZfgboNa7J5B4LMLNmfKuEF2M9u6v1b0a4rYPd1tNaXPlxwkBBtACw6TTqLbEfySjcDPHz0pBI9yEN6/cBL3WNt1kHzlI51YzQokMWKDQ=="
        }
        
        # 注意：实际使用时需要设置加密相关的请求头，如x-encryption-key-id, x-encryption-iv, x-encryption-key
        # 这里简化处理，不实现具体的加密逻辑
        
        return self.client.post(url, json=data, headers=headers)
        
    @api_method()
    def get_portal_index(self, encrypted_data: str, timestamp: int = None, **kwargs) -> requests.Response:
        """
        获取门户首页信息
        
        Args:
            encrypted_data: 加密的数据
            timestamp: 时间戳（毫秒），如果不提供则使用当前时间
            
        Returns:
            requests.Response: 响应对象，包含门户首页信息
        """
        url = '/student-course-entry-api/api/v2/portal/index'
        
        data = {
            "encryptedData": encrypted_data,
            "timestamp": timestamp
        }
        
        # 设置加密相关的请求头
        headers = {
            "Host": "gw-stu.test.xiaoluxue.cn",
            "content-type": "application/json; charset=UTF-8",
            "x-encryption-request": "true",
            "x-encryption-key-id": "w1w16wf8544i52zc",
            "x-encryption-iv": "k2dIFQ+RsGHLWMrA3g0rOQod4tGw4S01s8xihAQ6O7mTA1T0ZikxCRXoFBC0FLSGwdhMwZKD3CW87bq6AM6qtrQbX7iBk45+UMvVYvmyXK3JB9iNwHayqVGffMYCg8ia3oBAkM7eTZWZYRn0D38Ll1bcMTIZCpdvs2CCnqvwYb0NfNrdpEYq6mNqo7Zc1hd0mMDW6F9+qu4AtLiYydx1COkBuh1e7G7HfL8FbXiMkLCRNXxn7mclBHMZcfQcWHNR127kKge3FP4BaFFF2ZkBP0Dxhqud73iq2V0MLJS5IML/Bag4Lz1rMg+Z7mGohz1Ci142f89xOBWh7f3uq/IcFQ==",
            "x-encryption-key": "goK0ccRvYtrqdDab5a1Um28m/0b0XPTDYL6Ty/m2PdFq5k8aUD5Yo9J1ICh08LbvMM+mQfHGcNwEthP8gNQBGI8q910oOKIQydeSHwcJuIwatB1xy2PdutN74Q/4N2LlnM67JFyYlLF+2raxG7nsOEw9JZjfVLWmhIzCW/Y/ND0VbFH+MZerc5sNmuYY6KO01lOtbJXMhgHd0zw89/QqWi3meQl404qpqMY8eZGP1Bv0z/ZfgboNa7J5B4LMLNmfKuEF2M9u6v1b0a4rYPd1tNaXPlxwkBBtACw6TTqLbEfySjcDPHz0pBI9yEN6/cBL3WNt1kHzlI51YzQokMWKDQ=="
        }
        
        return self.client.post(url, json=data, headers=headers)
        
    @api_method()
    def get_subject_page_book_weak_knowledges(self, class_id: int, textbook_id: int,
                                             **kwargs) -> requests.Response:
        """
        获取教材弱知识点
        
        Args:
            class_id: 班级ID
            textbook_id: 教材ID
            
        Returns:
            requests.Response: 响应对象，包含教材弱知识点信息
        """
        url = '/student-course-entry-api/api/v1/subjectPage/bookWeakKnowledges'
        params = {
            "classId": class_id,
            "textbookId": textbook_id
        }
        return self.client.get(url, params=params)
        
    @api_method()
    def get_subject_page_active_users(self, class_id: int, subject_id: int,
                                     expire_seconds: int = 300, **kwargs) -> requests.Response:
        """
        获取学科页面活跃用户
        
        Args:
            class_id: 班级ID
            subject_id: 学科ID
            expire_seconds: 过期时间（秒），默认为300
            
        Returns:
            requests.Response: 响应对象，包含活跃用户信息
        """
        url = '/student-course-entry-api/api/v1/subjectPage/activeUsers'
        params = {
            "classId": class_id,
            "subjectId": subject_id,
            "expireSeconds": expire_seconds
        }
        return self.client.get(url, params=params)
        
    @api_method()
    def get_subject_page_unfinished_tasks(self, user_id: int, class_id: int, subject_id: int,
                                         page: int = 1, page_size: int = 100, **kwargs) -> requests.Response:
        """
        获取学科页面未完成任务
        
        Args:
            user_id: 用户ID
            class_id: 班级ID
            subject_id: 学科ID
            page: 页码，默认为1
            page_size: 每页数量，默认为100
            
        Returns:
            requests.Response: 响应对象，包含未完成任务列表
        """
        url = '/student-course-entry-api/api/v1/subjectPage/unfinishedTasks'
        params = {
            "userId": user_id,
            "classId": class_id,
            "subjectId": subject_id,
            "page": page,
            "pageSize": page_size
        }
        return self.client.get(url, params=params)