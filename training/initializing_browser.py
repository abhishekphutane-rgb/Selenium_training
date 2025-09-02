import time
from asyncio import wait_for

from selenium import webdriver
#opts=webdriver.ChromeOptions()
opts=webdriver.EdgeOptions()
opts.add_experimental_option("detach", True)

#c_driver = webdriver.Chrome(opts)
#f_driver = webdriver.Firefox()
e_driver= webdriver.Edge(opts)
time.sleep(25)
e_driver.close()
