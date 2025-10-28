# !/usr/bin/env python
# -*- coding: utf-8 -*-


import os
import time
import shutil

import pytest
from pytest import fixture


def pytest_addoption(parser):
    """注册新的命令行选项和ini文件参数"""
    parser.addoption("--server", action="store", help="服务器环境")
    parser.addoption("--model", action="store", help="设备model")
    parser.addoption("--project", action="store", help="项目名")
    parser.addoption("--env", action="store", help="环境")


def pytest_collection_modifyitems(session, config, items):
    for item in items:
        item.name = item.name.encode("utf-8").decode("unicode-escape")
        item._nodeid = item._nodeid.encode("utf-8").decode("unicode-escape")


def pytest_report_teststatus(report, config):
    if hasattr(config, '_metadata'):
        all_timeout_count = os.environ.get('all_timeout_count')
        timeout = os.environ.get('timeout_ts')
        if timeout:
            config._metadata[f"响应时长超过 {timeout}s 的接口数"] = all_timeout_count
        else:
            config._metadata["超过预期响应时长的接口请求数"] = all_timeout_count


def pytest_configure(config):
    # 确保 _metadata 属性存在（由 pytest-html 插件提供）
    if hasattr(config, '_metadata'):
        config._metadata["项目名称"] = "公版协议自动化测试"
        
        # config._metadata["测试case地址"] = "D:\project-total\microservice"
        
        # 删除java_Home
        config._metadata.pop("JAVA_HOME", '')
        config._metadata.pop("Python", '')
        config._metadata.pop("Packages", '')


@pytest.hookimpl(optionalhook=True)
def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend(["<p>所属部门：测试组</p>"])
    prefix.extend(["<p>测试人员：修继伟</p>"])


def pytest_html_results_table_header(cells):
    cells.insert(1, '<th>Description</th>')
    cells.insert(3, '<th class="sortable time" col="time">Time</th>')
    cells.pop()


def pytest_html_results_table_row(report, cells):
    # 检查report对象是否有description属性，避免CollectReport错误
    if hasattr(report, 'description') and report.description is not None:
        cells.insert(1, f'<td>{report.description}</td>')
    else:
        cells.insert(1, '<td>-</td>')
    cells.insert(3, f'<td class="col-time">{time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())}</td>')
    cells.pop()


def cleanup_pycache_files():
    """递归删除项目中的所有 __pycache__ 文件"""
    # 获取项目根目录（从当前文件位置向上查找）
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = current_dir

    # 向上查找项目根目录
    while True:
        parent = os.path.dirname(project_root)
        if parent == project_root:  # 已经到达根目录
            break
        if os.path.exists(os.path.join(parent, '.git')) or \
           os.path.exists(os.path.join(parent, 'requirements.txt')) or \
           os.path.exists(os.path.join(parent, 'setup.py')):
            project_root = parent
            break
        project_root = parent

    deleted_count = 0
    print(f"开始清理项目中的 __pycache__ 文件，项目根目录: {project_root}")

    # 递归删除所有 __pycache__ 目录
    for root, dirs, files in os.walk(project_root):
        if '__pycache__' in dirs:
            pycache_path = os.path.join(root, '__pycache__')
            try:
                shutil.rmtree(pycache_path)
                print(f"已删除: {pycache_path}")
                deleted_count += 1
            except Exception as e:
                print(f"删除失败 {pycache_path}: {e}")

    print(f"清理完成，共删除 {deleted_count} 个 __pycache__ 目录")
    return deleted_count


@pytest.fixture(scope="session", autouse=True)
def auto_cleanup_pycache():
    """测试会话结束后自动清除 __pycache__ 文件"""
    yield
    cleanup_pycache_files()




@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    report.description = str(item.function.__doc__)
    # report.nodeid = report.nodeid.encode("unicode_escape").decode("utf-8")  # 解决报告乱码（Jenkins环境打开）
