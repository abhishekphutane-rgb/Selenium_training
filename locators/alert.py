#alerts are not inspected in the DOM, so we cannot use locators for them
import time

from locators.findelements_implicit_wait import driver

####################################Example1########################################
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=opts)
wait_obj=WebDriverWait(driver,30)
driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(2)
driver.find_element('xpath','//button[text()="Confirmation Alert"]').click()
alert_obj=driver.switch_to.alert
time.sleep(2)
alert_obj.accept()

driver.find_element('xpath','//button[text()="Simple Alert"]').click()
alert_obj=driver.switch_to.alert
time.sleep(2)
alert_obj.dismiss()

driver.find_element('xpath','//button[text()="Prompt Alert"]').click()
alert_obj=driver.switch_to.alert
alert_obj.send_keys('Abhishek')
time.sleep(2)
alert_obj.accept()
######################################################Example2##send username and password######################################
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
#
# opts.add_experimental_option("detach",True)
# driver=webdriver.ChromeOptions(options=opts)
#
# driver.get('https://the-internet.herokuapp.com/basic_auth')
# https://username:password@URL

######################################################Example3 file upload##########
# from selenium import webdrivern
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options=opts)
# wait_obj=WebDriverWait(driver,30)
# driver.get('https://testautomationpractice.blogspot.com/')
# choose_file=driver.find_element('xpath','//input[@id="singleFileInput"]')
# file_path=r'C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\Abhi.docx'
# choose_file.send_keys(file_path)
# time.sleep(2)

######################################################Example4 push notifications##########
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# opts.add_argument('--disable-notifications')
# driver=webdriver.Chrome(options=opts)