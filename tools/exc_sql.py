import time

# from pages.base_page import BasePage
#
# archery_driver = BasePage()
# archery_driver.get('https://dmsmyself001.seawolferp.com/sqlquery/')
# time.sleep(3)

import pytest


# 被测函数（示例实现）
def validate_email(email: str) -> bool:
    """简单示例：判断是否为合法邮箱（包含@和至少一个点）"""
    if "@" not in email:
        return False
    local, domain = email.split("@", 1)
    if not local or not domain:
        return False
    if "." not in domain:
        return False
    return True


# 测试用例
class TestValidateEmail:
    """测试邮箱验证函数"""

    @pytest.mark.parametrize(
        "email, expected",
        [
            # 有效邮箱
            ("user@gmail.com", True),  # Gmail 邮箱
            ("admin@company.com", True),  # 企业邮箱
            ("first.last@sub.domain.com", True),  # 含多个点
            ("test+filter@example.org", True),  # 含加号
            ("123@abc.cn", True),  # 数字邮箱名

            # 无效邮箱
            ("noatsign", False),  # 缺少@
            ("@missinglocal", False),  # 缺少本地部分
            ("missingdomain@", False),  # 缺少域名
            ("nodot@domain", False),  # 域名无点
            (" spaces@domain.com", False),  # 含空格（这里简单实现会返回True，实际应验证）
            ("double@@at.com", False),  # 两个@
        ]
    )
    def test_validate_email(self, email, expected):
        """
        测试 validate_email 函数
        :param email: 待验证邮箱
        :param expected: 期望结果
        """
        assert validate_email(email) == expected


if __name__ == '__main__':
    pytest.main()
