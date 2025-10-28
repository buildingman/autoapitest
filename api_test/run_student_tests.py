# run_tests.py
import subprocess
import sys
import os
from utils.feishu_notifier import FeishuNotifier
import xml.etree.ElementTree as ET

def get_report_url():
    """
    获取HTML测试报告的URL
    
    在Jenkins环境中，构建可访问的报告链接
    在本地环境中，返回本地文件路径
    
    支持通过环境变量自定义配置：
    - JENKINS_EXTERNAL_URL: 完整的Jenkins外部访问地址（优先级最高）
      例如: https://jen-qa.xiaoluxue.cn
    - JENKINS_REPORT_NAME: Jenkins HTML Publisher中配置的报告名称
      默认: "HTML_Report" (会被URL编码为 HTML_5fReport)
      注意：下划线(_)会被编码为 _5f，空格会被编码为 _20
    
    Jenkins Web UI配置示例：
    Post-build Actions → Publish HTML reports
    - HTML directory to archive: .
    - Index page[s]: test_report.html
    - Report title: 自动化测试报告
    
    Returns:
        str: 报告URL或文件路径
    """
    # 检查是否在Jenkins环境中
    build_url = os.getenv('BUILD_URL')
    job_name = os.getenv('JOB_NAME')
    build_number = os.getenv('BUILD_NUMBER')
    
    # 获取Jenkins报告名称配置
    # 默认为 HTML_Report，在URL中会显示为 HTML_5fReport
    report_name = os.getenv('JENKINS_REPORT_NAME', 'HTML_5fReport')
    
    # 优先使用自定义的外部Jenkins URL
    external_jenkins_url = os.getenv('JENKINS_EXTERNAL_URL')
    
    print("\n" + "="*50)
    print("🔍 Jenkins环境检测")
    print("="*50)
    print(f"BUILD_URL: {build_url}")
    print(f"JOB_NAME: {job_name}")
    print(f"BUILD_NUMBER: {build_number}")
    print(f"JENKINS_EXTERNAL_URL: {external_jenkins_url}")
    print(f"JENKINS_REPORT_NAME: {report_name}")
    print("="*50 + "\n")
    
    if external_jenkins_url and job_name and build_number:
        # 使用自定义的外部URL构建报告地址
        # 确保URL末尾没有斜杠
        base_url = external_jenkins_url.rstrip('/')
        report_url = f"{base_url}/job/{job_name}/{build_number}/{report_name}/"
        print(f"✅ 使用外部Jenkins URL")
        print(f"📊 报告地址: {report_url}")
        return report_url
    elif build_url:
        # 使用Jenkins默认的BUILD_URL
        # 格式: {BUILD_URL}{report_name}/
        report_url = f"{build_url}{report_name}/"
        print(f"✅ 使用Jenkins内部URL")
        print(f"📊 报告地址: {report_url}")
        print(f"⚠️  这是内网地址，外网可能无法访问")
        return report_url
    else:
        # 本地环境 - 返回绝对路径
        local_path = os.path.abspath("test_report.html")
        print(f"✅ 本地环境")
        print(f"📊 报告路径: {local_path}")
        return local_path

def run_tests_and_notify(env):
    """运行测试并发送结果到飞书"""
    
    # 运行 pytest 并生成 JUnit XML 报告
    cmd = [
        "pytest",
        "-vs",
        "testcase/test_teacher/test_learning_situation.py",
        f"--env={env}",
        "--junitxml=test_results.xml",
        "--html=test_report.html",
        "--self-contained-html"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)

    # 打印pytest输出以便调试
    print("=== pytest 输出 ===")
    if result.stdout:
        print("STDOUT:", result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    print(f"pytest 返回码: {result.returncode}")
    print("==================")
    
    # 解析 XML 结果
    if os.path.exists("test_results.xml"):
        tree = ET.parse("test_results.xml")
        root = tree.getroot()
        
        # 获取 testsuite 元素（实际的测试数据在这里）
        testsuite = root.find('.//testsuite')
        if testsuite is None:
            testsuite = root
        
        total = int(testsuite.get('tests', 0))
        failures = int(testsuite.get('failures', 0))
        errors = int(testsuite.get('errors', 0))
        skipped = int(testsuite.get('skipped', 0))
        time_taken = float(testsuite.get('time', 0))
        
        passed = total - failures - errors - skipped
        failed = failures + errors
        
        # 收集失败详情
        error_details = []
        for testcase in root.findall('.//testcase'):
            failure = testcase.find('failure')
            error = testcase.find('error')
            if failure is not None:
                error_details.append(f"{testcase.get('name')}: {failure.get('message', '')}")
            elif error is not None:
                error_details.append(f"{testcase.get('name')}: {error.get('message', '')}")
        
        # 发送到飞书
        webhook_url = os.getenv('FEISHU_WEBHOOK_URL', 'https://open.feishu.cn/open-apis/bot/v2/hook/5546a26b-4887-4a67-8128-1feaf2d6c1b3')
        notifier = FeishuNotifier(webhook_url)
        
        # 获取报告URL
        report_url = get_report_url()
        
        details = "\n".join(error_details[:5]) if error_details else None
        success = notifier.send_test_result(
            passed=passed,
            failed=failed,
            skipped=skipped,
            total_time=time_taken,
            details=details,
            report_url=report_url,
            env=env
        )
        
        if success:
            print("✅ 测试结果已发送到飞书")
        else:
            print("❌ 发送飞书消息失败")

        # 如果测试都通过了，强制返回0
        if failed == 0 and total > 0:
            print("✅ 所有测试都通过，返回成功退出码 0")
            return 0
        else:
            print(f"❌ 存在 {failed} 个失败/错误的测试")
            return result.returncode
    else:
        print("⚠️  测试结果文件不存在，返回pytest原始退出码")
        return result.returncode

import argparse
import sys

def parse_args():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description='运行测试并通知结果')
    parser.add_argument('--env', 
                       choices=['test', 'test2', 'test3', 'test4', 'prod'],
                       default='test',
                       help='指定运行环境 (默认: test)')
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()
    print(f"🎯 运行环境: {args.env}")
    exit_code = run_tests_and_notify(args.env)
    print(f"🏁 脚本执行完成，退出码: {exit_code}")
    if exit_code == 0:
        print("✅ 所有测试通过")
    else:
        print("❌ 测试失败或发生错误")
    sys.exit(exit_code)