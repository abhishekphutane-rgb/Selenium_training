import time
import pytest
from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)


@pytest.fixture(scope='class', params=['chrome'])
def launching_browser(request):
    parameter = request.param

    if parameter == 'chrome':
        driver = webdriver.Chrome()
    elif parameter == 'edge':
        driver = webdriver.Edge()
    elif parameter == 'firefox':
        driver = webdriver.Firefox()

    #driver = webdriver.Chrome(opts)
    driver.implicitly_wait(10)
    driver.get('https://demowebshop.tricentis.com/')
    time.sleep(2)
    yield driver
    driver.close()
