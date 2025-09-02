import time
from selenium import webdriver

from training.browser_action import driver

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
driver.get("https://www.myntra.com/")
time.sleep(2)

#there are 2 types of webelement methods
#1. find_element()  --> it will find single webelement sysntax= driver.find_element("locator_name","locator_value")
#2. find_elements() --> it will find multiple webelement sysntax= driver.find_elements("locator_name","locator_value")

# if not able to inspect the element use shortcut
#1. ctrl+shift+c
#2.ctrl+shift+i
#first word in HTML code is tag name a stands for anchor tag
#attribute name='attribute value' together called as attributes
#There are 8 locators in selenium
#1.id
#2.name
#3.class name
#4.tag name
#5.link text
#6.partial link text
#7.xpath
#8.css selector
