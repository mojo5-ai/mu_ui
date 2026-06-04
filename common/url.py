#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
URL 配置文件

集中管理项目所有使用的 URL 地址。
从配置中心读取 URL 配置，支持多环境切换。

URL 构建说明：
    - 使用 urllib.parse.urljoin 安全地拼接 URL
    - 避免字符串拼接导致的斜杠问题
    - 支持配置多环境（host）下的不同服务地址

配置来源：
    - host: 基础域名，如 https://talent.seawolferp.com
    - server: 相对路径，如 /resumeMgt

使用示例：
    from common.url import LOGIN_URL, SCP_URL
    print(f'登录地址: {LOGIN_URL}')
    print(f'SCP地址: {SCP_URL}')
"""

from urllib.parse import urljoin

from config.config import URL_CONFIG


def _build_url(base: str, path: str) -> str:
    """
    构建完整的 URL 地址

    使用 urljoin 安全拼接 base 和 path：
        - 自动处理斜杠
        - 避免重复斜杠
        - path 为绝对路径时直接返回 path

    参数：
        base: 基础地址（通常包含协议和域名）
        path: 相对路径（以 / 开头）

    返回：
        拼接后的完整 URL

    示例：
        _build_url('https://example.com', '/api/users')
        # -> 'https://example.com/api/users'

        _build_url('https://example.com/', '/api/users')
        # -> 'https://example.com/api/users'
    """
    # 去除 path 开头的斜杠，避免 urljoin 重复处理
    clean_path = path.lstrip('/')
    return urljoin(base.rstrip('/') + '/', clean_path)


# ========== URL 构建 ==========

# 登录页面 URL
# 基础地址 + 登录路径
LOGIN_URL = _build_url(
    URL_CONFIG.get('host', ''),
    URL_CONFIG.get('login', '')
)

# SCP 页面 URL
# 基础地址 + 第一个服务器路径
# server 配置支持多个逗号分隔的路径，取第一个
_servers = URL_CONFIG.get('server', '').split(',')
_scp_path = _servers[0] if _servers else ''
SCP_URL = _build_url(URL_CONFIG.get('host', ''), _scp_path)


if __name__ == '__main__':
    """
    调试用：打印所有 URL 配置
    """
    print(f"基础域名 (host): {URL_CONFIG.get('host')}")
    print(f"服务器路径 (server): {URL_CONFIG.get('server')}")
    print(f"登录路径 (login): {URL_CONFIG.get('login')}")
    print()
    print(f"LOGIN_URL: {LOGIN_URL}")
    print(f"SCP_URL: {SCP_URL}")
    print()
    print(f"URL_CONFIG 完整内容: {dict(URL_CONFIG)}")
