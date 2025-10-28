"""飞书通知器模块"""
import requests
import json
from typing import Optional
import urllib3

# 禁用 SSL 警告
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class FeishuNotifier:
    """飞书消息通知器"""
    
    def __init__(self, webhook_url: str):
        """
        初始化飞书通知器
        
        Args:
            webhook_url: 飞书机器人 webhook 地址
        """
        self.webhook_url = webhook_url
    
    def send_test_result(
        self,
        passed: int,
        failed: int,
        skipped: int,
        total_time: float,
        details: Optional[str] = None,
        report_url: Optional[str] = None,
        env: Optional[str] = None
    ) -> bool:
        """
        发送测试结果到飞书

        Args:
            passed: 通过的测试数量
            failed: 失败的测试数量
            skipped: 跳过的测试数量
            total_time: 总耗时（秒）
            details: 失败详情
            report_url: HTML测试报告地址
            env: 运行环境 (test, test2, test3, test4, prod)

        Returns:
            bool: 发送是否成功
        """
        total = passed + failed + skipped
        status_emoji = "✅" if failed == 0 else "❌"

        # 构建标题，包含环境信息
        env_text = f"[{env.upper()}] " if env else ""
        title = f"{status_emoji} {env_text}自动化测试结果"

        # 构建消息内容
        message = {
            "msg_type": "interactive",
            "card": {
                "header": {
                    "title": {
                        "tag": "plain_text",
                        "content": title
                    },
                    "template": "green" if failed == 0 else "red"
                },
                "elements": [
                    {
                        "tag": "div",
                        "fields": [
                            {
                                "is_short": True,
                                "text": {
                                    "tag": "lark_md",
                                    "content": f"**总计:** {total}"
                                }
                            },
                            {
                                "is_short": True,
                                "text": {
                                    "tag": "lark_md",
                                    "content": f"**通过:** {passed}"
                                }
                            },
                            {
                                "is_short": True,
                                "text": {
                                    "tag": "lark_md",
                                    "content": f"**失败:** {failed}"
                                }
                            },
                            {
                                "is_short": True,
                                "text": {
                                    "tag": "lark_md",
                                    "content": f"**跳过:** {skipped}"
                                }
                            },
                            {
                                "is_short": False,
                                "text": {
                                    "tag": "lark_md",
                                    "content": f"**耗时:** {total_time:.2f}秒"
                                }
                            }
                        ]
                    }
                ]
            }
        }
        
        # 添加失败详情
        if details:
            message["card"]["elements"].append({
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": f"**失败详情:**\n{details}"
                }
            })
        
        # 添加报告链接
        if report_url:
            # 判断是否为 http/https 链接
            if report_url.startswith(('http://', 'https://')):
                # 在线报告，使用可点击的按钮
                message["card"]["elements"].append({
                    "tag": "action",
                    "actions": [
                        {
                            "tag": "button",
                            "text": {
                                "tag": "plain_text",
                                "content": "查看详细报告"
                            },
                            "type": "primary",
                            "url": report_url
                        }
                    ]
                })
            else:
                # 本地文件，显示路径文本
                message["card"]["elements"].append({
                    "tag": "div",
                    "text": {
                        "tag": "lark_md",
                        "content": f"**测试报告路径:**\n`{report_url}`"
                    }
                })
        
        try:
            response = requests.post(
                self.webhook_url,
                headers={"Content-Type": "application/json"},
                data=json.dumps(message),
                timeout=10,
                verify=False  # 禁用 SSL 证书验证
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("StatusCode") == 0 or result.get("code") == 0
            else:
                print(f"发送失败，状态码: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"发送飞书消息时出错: {str(e)}")
            return False