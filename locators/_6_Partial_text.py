from selenium import webdriver
import time

from selenium.webdriver.common.by import By

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)
driver.find_element('partial link text', 'Books').click()
time.sleep(2)


# driver.get('https://kushals.com/')
# time.sleep(2)
