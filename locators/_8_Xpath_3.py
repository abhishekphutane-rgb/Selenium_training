from selenium import webdriver
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
driver.get('https://www.makemytrip.com/')
time.sleep(2)
driver.maximize_window()
time.sleep(2)
driver.find_element('xpath','//span[@class="commonModal__close"]').click()
time.sleep(2)
driver.find_element('xpath','//span[text()="Departure"]').click()
time.sleep(2)
def select_date(month,date):
    while True:
        try:
            driver.find_element('xpath',f'//div[text()="{month}"]/../..//p[text()="{date}"]').click()
            break
        except:
            driver.find_element('xpath','//span[@aria-label="Next Month"]').click()
select_date('July 2026','25')

#
# while True:
#     try:
#         driver.find_element('xpath','//div[text()="April 2026"]/../..//p[text()="30"]').click()
#         break
#     except:
#         driver.find_element('xpath','//span[@aria-label="Next Month"]').click()
#
