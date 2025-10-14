from selenium import webdriver
import time
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=webdriver.Chrome(opts)
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# for r in range(2,8):
#     for c in range(1,5):
#         data=driver.find_element('xpath',f"//table[@name='BookTable']//tr[{r}]/td[{c}]")
#         print(data.text,end='\t\t')
#     print()
# '''
# #2nd row
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[2]/td[1]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[2]/td[2]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[2]/td[3]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[2]/td[4]")
#
# #3rd row
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[3]/td[1]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[3]/td[2]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[3]/td[3]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[3]/td[4]")
# #4th row
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[4]/td[1]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[4]/td[2]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[4]/td[3]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[4]/td[4]")
# #5th row
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[5]/td[1]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[5]/td[2]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[5]/td[3]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[5]/td[4]")
# #6th row
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[6]/td[1]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[6]/td[2]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[6]/td[3]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[6]/td[4]")
# #7th row
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[7]/td[1]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[7]/td[2]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[7]/td[3]")
# driver.find_element('xpath',"//table[@name="BookTable"]//tr[7]/td[4]")
# #8th row
# '''
##################################################################################Eg1
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=webdriver.Chrome(opts)
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
# driver.maximize_window()
# time.sleep(2)
#
# footer_elements= driver.find_elements('xpath','//div[@class="footer-menu-wrapper"]//a')
# #print(footer_elements)# list of web elements [wb1,wb2,wb3......wb22]
# for ele in footer_elements:
#     print(ele.text)
# time.sleep(2)
#
# driver.close()

##################################################################################Eg2
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=webdriver.Chrome(opts)
# driver.get('https://www.myntra.com/')
# time.sleep(2)
# driver.maximize_window()
# time.sleep(2)
#
# popular_elements= driver.find_elements('xpath','//div[@class="desktop-pSearchlinks"]/a')
# #print(footer_elements)# list of web elements [wb1,wb2,wb3......wb22]
# for ele in popular_elements:
#     print(ele.text)
# time.sleep(2)
#
# driver.close()
##################################################################################Eg3
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=webdriver.Chrome(opts)
# driver.get('https://www.python.org/')
# time.sleep(2)
# all_links=driver.find_elements('tag name','a')
# for link in all_links:
#     print(link.get_attribute('href'))
#
# #print(all_links)
# time.sleep(2)
# driver.close()
##################################################################################Eg4
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
driver.get(r'C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\demo.html')
time.sleep(2)
all_textboxes= driver.find_elements('xpath','//input[@name="fname"]')
lst=['abhi,','ramya','sai','nani','teja','shraddha','kavya','manasa','anusha']

for textbox,data in zip(all_textboxes,lst):
        textbox.send_keys(data)
time.sleep(1)

