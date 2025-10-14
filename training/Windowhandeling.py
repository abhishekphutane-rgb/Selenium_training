from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver import ActionChains
import time
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=webdriver.Chrome(opts)
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
# driver.maximize_window()
#
# driver.find_element('xpath','//a[text()="Google+"]').click()
# time.sleep(2)
#
# handels=driver.window_handles
# print(handels)
#
#
# driver.switch_to.window(handels[1])
# time.sleep(2)
# print(driver.title)
# driver.find_element('xpath','//input[@placeholder="Search blog"]').send_keys('Google pixel 10')
# time.sleep(2)
#
# driver.switch_to.window(handels[0])
# driver.find_element('xpath','//a[text()="YouTube"]').click()
# time.sleep(2)
# handels2=driver.window_handles
# print(handels2)
# driver.switch_to.window(handels2[2])
# driver.find_element('xpath','//input[@name="search_query"]').send_keys('python Selenium')

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
opts.add_argument('--disable-notifications')

driver.get('https://www.myntra.com/')
time.sleep(2)
driver.maximize_window()
ac_obj=ActionChains(driver)

home = driver.find_element('xpath','(//a[text()="Home"])[1]')
time.sleep(2)

ac_obj.move_to_element(home).perform()
driver.find_element('xpath','//a[text()="Cups and Mugs"]').click()
time.sleep(2)
driver.find_element('xpath','//h4[@class="product-product"]').click()
time.sleep(2)
handels=driver.window_handles
print(handels)
driver.switch_to.window(handels[1])
time.sleep(2)
driver.find_element('xpath','//div[text()="ADD TO BAG"]').click()
time.sleep(2)
driver.switch_to.window(handels[0])
driver.find_element('xpath','(//h4[@class="product-product"])[3]').click()
time.sleep(2)
handels2=driver.window_handles
print(handels2)
driver.switch_to.window(handels2[2])
driver.find_element('xpath','//div[text()="ADD TO BAG"]').click()
time.sleep(2)




