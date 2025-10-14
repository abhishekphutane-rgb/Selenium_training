from selenium import webdriver
import time
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
# driver.get('https://in.linkedin.com/')
# time.sleep(2)
# driver.maximize_window()
# google_frame=driver.find_element('xpath','//iframe[@title="Sign in with Google Button"]')
# driver.switch_to.frame(google_frame)
# time.sleep(2)
# driver.find_element('xpath','//span[text()="Continue with Google"]').click()
# time.sleep(2)
# #switch back to the main page
# driver.switch_to.parent_frame()
# time.sleep(2)
# #scroll down until youtube link
# ac_obj=ActionChains(driver)
# ele=driver.find_element('xpath','//h2[contains(text(), "Join your colleagues")]')
# ac_obj.scroll_to_element(ele).perform()
# time.sleep(2)
#
# youtube_frame= driver.find_element('xpath','//iframe[@title="Gayatri Iyer: In it to chase my dream | #InItTogether"]')
#
# driver.switch_to.frame(youtube_frame)
# time.sleep(2)
# driver.find_element('xpath','//button[@aria-label="Play"]').click()
# time.sleep(5)

driver.get(r'C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\iframe.html')
time.sleep(2)
driver.maximize_window()
frame1=driver.find_element('xpath','//iframe[@id="FR1"]')
driver.switch_to.frame(frame1)
driver.find_element('xpath','//input[@id="small-searchterms"]').send_keys('Insurance')
time.sleep(2)
driver.switch_to.parent_frame()
time.sleep(2)
frame2=driver.find_element('xpath','//iframe[@id="FR2"]')
driver.switch_to.frame(frame2)
driver.find_element('xpath','//input[@id="search_form"]').send_keys('Vehicle insurance')
driver.find_element('xpath','//i[@class="fa fa-search"]').click()
time.sleep(2)











