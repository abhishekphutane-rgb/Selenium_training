import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=opts)
# driver.get('https://www.giva.co/')
# time.sleep(2)
#
#
# #syntax://tagname[contains(text(),"partial_text")]
# driver.find_element('xpath','//span[contains(text(),"Gold with Lab Diamonds")]').click()
# time.sleep(2)
#
#
# driver.find_element('xpath','//span[contains(text(),"GIVA Gift Card")]').click()
# time.sleep(5)
# driver.back()
# driver.find_element('xpath','//span[contains(text(),"Men Jewellery")]").click()
# time.sleep(2)
#
# driver.get('https://www.malabargoldanddiamonds.com/')
# time.sleep(2)
# driver.find_element('xpath','(//a[contains(text(),"Uncut Diamond")])[1]').click()
# time.sleep(2)
# driver.find_element('xpath','(//a[contains(text(),"Silver")])[1]').click()
# time.sleep(2)




