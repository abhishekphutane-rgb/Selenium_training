# import time
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
import time

###########################################################Example 1   wait until element load ########################################
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=webdriver.Chrome(opts)
# wait_obj=WebDriverWait(driver,30)  ## explicit wait
#
#
# driver.get(r'C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\loading.html')
#
# driver.maximize_window()
# wait_obj.until(EC.visibility_of_element_located(('xpath','//div[contains(text(),"FirstName")]')))
# driver.find_element('xpath','//input[@name="fname"]').send_keys('Abhishek')
# driver.find_element('xpath','//input[@name="lname"]').send_keys('Kumar')

##########################################################Example 3  wait until element load ########################################
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
wait_obj=WebDriverWait(driver,40)  ## explicit wait

driver.get(r'C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\progressbar.html')

driver.find_element('xpath','//button[text()="Click Me"]').click()
wait_obj.until(EC.visibility_of_element_located(('xpath','//div[contains(text(),"100%")]')))
time.sleep(2)
driver.find_element('xpath','//button[text()="Click Me"]').click()



#############################Eg2######################################
#wait_obj=WebDriverWait(driver,60)  ## explicit wait
# driver.implicitly_wait(60)  ## implicit wait
# driver.get('https://saucedemo.com/')
# driver.maximize_window()
# driver.find_element('id','user-name').send_keys('standard_user')
# driver.find_element('id','password').send_keys('secret_sauce')
# driver.find_element('id','login-button').click()
#
# try:
#     wait_obj.until(EC.visibility_of_element_located(('xpath','//span[text()="Products"]'))):
#     print('login success')
# except:
#     print('login failed')
# if 'products is visible':
#     print('login success')
# else:
#     print('login failed')
#







#
# driver.get('https://www.youtube.com/')
# )
# driver.maximize_window()
# driver.find_element('xpath',"//form[@class="ytSearchboxComponentSearchForm"]).send_keys('Kantara')




