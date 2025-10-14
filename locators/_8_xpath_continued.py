import time
from selenium import webdriver



opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
# driver.get('https://www.flipkart.com/')
# time.sleep(2)
# driver.maximize_window()
# driver.find_element('xpath',"//span[text()='Flight Bookings']").click()
# time.sleep(2)
# driver.back()
# time.sleep(2)
# driver.find_element('xpath',"//span[text()='Mobiles & Tablets']").click()
# time.sleep(2)
# driver.find_element('xpath',"//a[text()='Login']").click()
# time.sleep(2)
driver.get('https://www.youtube.com/')
time.sleep(2)
driver.maximize_window()
driver.find_element('xpath',"//form[@class="ytSearchboxComponentSearchForm"]).send_keys('Kantara')
time.sleep(2)



