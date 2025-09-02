import time

from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver =webdriver.Chrome(opts)

driver.get("https://www.myntra.com/")
time.sleep(2)

driver.minimize_window()
time.sleep(2)

driver.maximize_window()
time.sleep(2)

#take screenshot
driver.save_screenshot("myntra_ss.png")
driver.save_screenshot(r"C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\myntra_ss2.png")

#click on back button
driver.back()
time.sleep(2)
#click on forward button
driver.forward()
time.sleep(2)
#refresh the page
driver.refresh()
time.sleep(2)

# full screen window
driver.fullscreen_window()
time.sleep(2)

print(driver.current_url)
print(driver.title)
print(driver.name)

driver.close()
