from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
opts.add_argument("--disable-notifications")

# driver.get(r'C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\demo.html')

##Single select listbox
# listbox=driver.find_element('xpath','//select[@id="standard_cars"]')
# select_obj=Select(listbox)  # creating the object of Select class and passing the listbox element
# select_obj.select_by_index(4)   # selecting the option by index
# time.sleep(2)
# select_obj.select_by_index(6)
# time.sleep(2)
# select_obj.select_by_value('bmw')  # selecting the option by value
# time.sleep(2)
# select_obj.select_by_visible_text('Audi') # selecting the option by visible text
# time.sleep(2)
# select_obj.select_by_visible_text('Jaguar')
##Multi select listbox
# multi_listbox=driver.find_element('xpath','//select[@id="multiple_cars"]')
# select_obj=Select(multi_listbox)  # creating the object of Select class and passing the list box element as parameter

### selecting the option by index
# select_obj.select_by_index(2)
# time.sleep(2)
# select_obj.select_by_index(4)
# time.sleep(2)
# select_obj.select_by_index(6)
# time.sleep(2)
########## selecting the option by value
#select_obj.select_by_value('min')

####### selecting the option by visible text
# time.sleep(2)
# select_obj.select_by_visible_text('Audi')
# time.sleep(2)
# select_obj.select_by_visible_text('Jaguar')
#########################Example2#########################
# ##Non standard dropdown
# driver.get('https://www.irctc.co.in/nget/train-search')
# time.sleep(2)
# driver.find_element('xpath','//button[@class="btn btn-primary"]').click()
# time.sleep(2)


#Example 3
driver.get(r'C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\demo.html')
time.sleep(2)
listbox=driver.find_element('xpath','//select[@id="standard_cars"]')
select_obj=Select(listbox)

all_cars=driver.find_elements('xpath','//select[@id="standard_cars"]/option')


#Select by index
# print(all_cars)
# for i in range(0,len(all_cars)):
#     select_obj.select_by_index(i)
#     time.sleep(0.5)

#Select by values
# for car in all_cars:
#     value = car.get_attribute('value')
#     select_obj.select_by_value(value)
#     time.sleep(1)

#Select by visible text
for car in all_cars:
    ele_text=car.text
    select_obj.select_by_visible_text(ele_text)
    time.sleep(1)