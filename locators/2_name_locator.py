from selenium import webdriver
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)



driver.get('https://www.instagram.com/')
time.sleep(2)
driver.maximize_window()
driver.find_element('name','username').send_keys('abc@123')
time.sleep(2)
