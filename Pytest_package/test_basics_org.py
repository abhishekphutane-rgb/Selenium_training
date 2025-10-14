import time
from symtable import Class

from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
driver.get('https://demowebshop.tricentis.com/register')
driver.maximize_window()
time.sleep(2)

class TestRegister:
    def test_reg_link(self):
        driver.find_element('xpath','//a[text()="Register"]').click()
        time.sleep(2)
    def test_gender_btn(self):
        driver.find_element('id', 'gender-male').click()
        time.sleep(2)
    def test_fname(self):
        driver.find_element('id', 'FirstName').send_keys('Ram')
        time.sleep(2)
    def test_lname(self):
        driver.find_element('id', 'LastName').send_keys('Sharma')
        time.sleep(2)
    def test_reg_email(self):
        driver.find_element('id', 'Email').send_keys('ram@gamil.com')
        time.sleep(2)
    def test_reg_pwd(self):
        driver.find_element('id', 'Password').send_keys('Ram@123')
        time.sleep(2)
    def test_reg_cpwd(self):
        driver.find_element('id', 'ConfirmPassword').send_keys('Ram@123')
        time.sleep(2)

class TestLogin:
    def test_login_link(self):
        driver.find_element('xpath', '//a[text()="Log in"]').click()
        time.sleep(2)
    def test_login_email(self):
        driver.find_element('id', 'Email').send_keys('Ram@gmail.com')
        time.sleep(2)
    def test_login_pwd(self):
        driver.find_element('id', 'Password').send_keys('Ram@123')
        time.sleep(2)
