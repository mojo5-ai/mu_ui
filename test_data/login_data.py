#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# author: jamin
# date: 2024/8/5
# description: UI Python script.

login_success_data = [{
        'title': '登陆成功：管理员',
        'username': 'admin_01',
        'password': 'Mugroup123*',
        'expected': '登陆成功'
    },
    {
        'title': '登陆成功：采购员A',
        'username': 'scp_staffA',
        'password': 'Mugroup123',
        'expected': '登陆成功'
    }
]


login_false_data = [
    {
        'username': 'admin_01',
        'password': 'Mugroup123',
        'expected': '登陆失败'
    },
    {
        'title': '登陆失败：密码错误',
         'username': 'invalid_user2',
         'password': 'wrong_password2',
         'expected': '登陆失败'
     }

]