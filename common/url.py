#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# author: jamin
# date: 2024/8/11
# description: UI Python script.

from config.config import URL_CONFIG


"""
URL配置
"""
LOGIN_URL = URL_CONFIG.get('host')
SCP_URL = URL_CONFIG.get('host')+URL_CONFIG.get('server').split(',')[0]


if __name__ == '__main__':
    print(LOGIN_URL)
    print(SCP_URL)
    print(type(tuple(URL_CONFIG.get('server'))))
