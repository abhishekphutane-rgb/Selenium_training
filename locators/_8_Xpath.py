import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)

driver.get('https://saucedemo.com/')
time.sleep(2)
driver.maximize_window()

driver.find_element('xpath', "//input[@id='user-name']").send_keys('standard_user')
time.sleep(2)
time.sleep(2)
driver.find_element('xpath', "//input[@id='password']").send_keys('secret_sauce')
time.sleep(2)
driver.find_element('xpath', "//input[@id='login-button']").click()
#driver.find_element('xpath',"//input[@id="login-button"]").click()
time.sleep(2)

#Absolute Xpath

# driver.find_element('xpath','html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input').send_keys('standard_user')
# time.sleep(2)
# driver.find_element('xpath','html/body/div/div/div[2]/div[1]/div/div/form/div[2]/input').send_keys('secret_sauce')
# time.sleep(2)
# driver.find_element('xpath','html/body/div/div/div[2]/div[1]/div/div/form/input').click()


''' 
Xpath: to locate any element on the application uniquly, we go for Xpath. we can locate the elements using attributes, can locate using text,
 
 
 Thete are two types of Xpath:
    1. Absolute Xpath: Start with root of application.It starts with single slash(/), it will take the complete path of the element from the root element to the destination element.
                        It is not recommended to use absolute Xpath, because if there is any change in the application, the Xpath will be changed.
                        Eg: /html/body/div[2]/div/div/div[1]/div[1]/div/div/div/div/div[2]/div[1]/div/form/div[1]/div[1]/div/label/input
                        
                        
    2. Relative Xpath: It does not start from root of html. It starts with double slash(//), it will take the path of the element from any element to the destination element.
                        It is recommended to use relative Xpath, because if there is any change in the application, the Xpath will not be changed.
                        Eg: //input[@name='username']
    Syntax: //tagname[@attribute='value']
            //tagname[text()='value']
            //tagname[contains(@attribute,'value')]
            //tagname[contains(text(),'value')]
            //tagname[starts-with(@attribute,'value')]
            //tagname[starts-with(text(),'value')]
            //tagname[ends-with(@attribute,'value')]
            //tagname[ends-with(text(),'value')]
            //tagname[@attribute1='value1' and @attribute2='value2']
            //tagname[@attribute1='value1' or @attribute2='value2']
            (//tagname[@attribute='value'])[index]
            (//tagname[text()='value'])[index]
            (//tagname[contains(@attribute,'value')])[index]
            (//tagname[contains(text(),'value')])[index]
            (//tagname[starts-with(@attribute,'value')])[index]
            (//tagname[starts-with(text(),'value')])[index]
            (//tagname[ends-with(@attribute,'value')])[index]
            (//tagname[ends-with(text(),'value')])[index]
            (//tagname[@attribute1='value1' and @attribute2='value2'])[index]
            (//tagname[@attribute1='value1' or @attribute2='value2'])[index]
            
'''









































