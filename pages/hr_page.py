import time
from time import sleep

import pytest

from common.url import LOGIN_URL
from pages.base_page import BasePage


class HRPage(BasePage):


    url = 'https://talent.seawolferp.com/resumeMgt'
    name_locator = ('id', 'name')
    email_locator = ('id', 'email')
    phone_locator = ('id', 'phone')
    ageRange_locator = ('id', 'ageRange')
    channel_locator = ('id', 'channel')
    keyword_locator = ('id', 'keyword')
    search_button = ('class', 'ant-btn')

    def search_success(self, name, email, phone):

        self.get(self.url)
        self.input_text(self.name_locator, name)
        sleep(1)
        self.input_text(self.email_locator, email)
        sleep(1)
        self.input_text(self.phone_locator, phone)
        sleep(1)

        self.click(self.search_button)



    def search_false(self, name, email, phone):
        self.get(self.url)
        self.input_text(self.name_locator, name)
        self.input_text(self.email_locator, email)
        self.input_text(self.phone_locator, phone)
        self.click(self.search_button)



if __name__ == '__main__':
    hr_page = HRPage()
    hr_page.search_success('倪世通','nst1108@icloud.com','17553021677')
    hr_page.screenshot()

