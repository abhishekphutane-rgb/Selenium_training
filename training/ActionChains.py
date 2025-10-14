from selenium import webdriver
import time
from selenium.webdriver.common.action_chains import ActionChains

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
ac_obj=ActionChains(driver)
# driver.get('https://www.myntra.com/')
# time.sleep(2)
# driver.maximize_window()
# ##################  mouse hovering opertaions
#
# men= driver.find_element('xpath','(//a[text()="Men"])[1]')
# ac_obj.move_to_element(men).perform()
# time.sleep(1)
#
# kids= driver.find_element('xpath','(//a[text()="Kids"])[1]')
# ac_obj.move_to_element(kids).perform()
# time.sleep(1)
#
# genz= driver.find_element('xpath','(//a[text()="Genz"])[1]')
# ac_obj.move_to_element(genz).perform()
# time.sleep(1)

###################   double click operation
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.maximize_window()
# ele1=driver.find_element('xpath','//button[text()="Copy Text"]')
# ac_obj.double_click(ele1).perform()
# time.sleep(2)
# ele2=driver.find_element('xpath','//label[text()="Name:"]')
# ac_obj.double_click(ele2).perform()
# time.sleep(2)
# ###########################  right click operation
# ele0= driver.find_element('xpath','//h2[text()="Dynamic Button"]')
# ac_obj.context_click((ele0)).perform()
# time.sleep(2)
# driver.close()

###########################################scroll up and down operation
from selenium.webdriver.common.keys import Keys
# driver.get('https://www.myntra.com/')
# time.sleep(2)
# driver.maximize_window()
#
#
# ######### scroll down till a specific webelement  ##########
# scr=driver.find_element('xpath','//a[text()=" ONLINE SHOPPING "]')
# ac_obj.scroll_to_element(scr).perform()
# time.sleep(2)
#
# ################## pagedown-pageup scroll ##################
#
# ac_obj.send_keys(Keys.PAGE_UP).perform()
# time.sleep(2)
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(1)
# ac_obj.send_keys(Keys.PAGE_UP).perform()
#
# ##################### Scroll till end of the page #####################
# time.sleep(2)
# ac_obj.send_keys(Keys.END).perform()
# time.sleep(2)
# ac_obj.send_keys(Keys.HOME).perform()
################################Drag and drop operation ##########################
driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(2)
driver.maximize_window()
ele=driver.find_element('xpath','//h2[text()="SVG Elements"]')
ac_obj.scroll_to_element(ele).perform()
time.sleep(2)
draggable_ele= driver.find_element('xpath','//div[@id="draggable"]')
droppable_ele= driver.find_element('xpath','//div[@id="droppable"]')
ac_obj.drag_and_drop(draggable_ele,droppable_ele).perform()
time.sleep(2)


