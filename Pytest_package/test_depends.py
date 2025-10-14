from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
import pytest
import time

from locators.findelements_implicit_wait import wait_obj

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

@pytest.fixture(scope='module')
def setup():
    driver = webdriver.Chrome(opts)
    driver.implicitly_wait(10)
    driver.get('https://saucedemo.com/')
    time.sleep(2)
    yield driver

@pytest.mark.dependency()           #Independent testcase
def test_login(setup):
    driver=setup
    driver.find_element('xpath', '//input[@id="user-name"]').send_keys('standard_user')
    time.sleep(2)
    driver.find_element('xpath', '//input[@id="password"]').send_keys('secret_sauceeeee')
    time.sleep(2)
    driver.find_element('xpath', '//input[@id="login-button"]').click()
    time.sleep(2)
    wait_obj.until(expected_conditions.url_contains('inventory'))

@pytest.mark.depencency(depends=['test_login'])   #Dependent testcase
def test_logout(setup):
    driver = setup
    driver.find_element('xpath', '//button[@id="react-burger-menu-btn"]').click()
    time.sleep(2)
    driver.find_element('xpath', '//a[text()="Lougout"]').click()
    time.sleep(2)

#pytest test_depends.py -vs for running this file alone
#pytest Pytest_package -vs for running the package alone
#pytest . -vs for running the entire folder
#Command to generate html report- pytest test_depends.py -vs --html="filename.html"