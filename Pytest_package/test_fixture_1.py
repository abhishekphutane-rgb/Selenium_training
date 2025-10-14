from selenium import webdriver
# import pytest
# import time

# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# @pytest.fixture(scope='class')
# def launcing_browser():
#     driver = webdriver.Chrome(opts)
#     driver.implicitly_wait(10)
#     driver.get('https://demowebshop.tricentis.com/')
#     time.sleep(2)
#     yield driver
#     driver.close()


class TestRegister:

    def test_reg_link(self, launching_browser):
        launcing_browser.find_element('xpath', '//a[text()="Register"]').click()
        time.sleep(2)

    def test_gender_btn(self,launching_browser):
        launcing_browser.find_element('id','gender-male').click()
        time.sleep(2)

    def test_fname(self,launching_browser):
        launcing_browser.find_element('id','FirstName').send_keys('Ram')
        time.sleep(2)

    def test_lname(self,launching_browser):
        launcing_browser.find_element('id','LastName').send_keys('Sharma')
        time.sleep(2)
    def test_reg_email(self,launching_browser):
        launcing_browser.find_element('id','Email').send_keys('abc@gmail.com')
        time.sleep(2)

    def test_reg_pwd(self,launching_browser):
        launcing_browser.find_element('id','Password').send_keys('Ram@123')
        time.sleep(2)

    def test_reg_cpwd(self,launching_browser):
        launcing_browser.find_element('id','ConfirmPassword').send_keys('Ram@123')
        time.sleep(2)



