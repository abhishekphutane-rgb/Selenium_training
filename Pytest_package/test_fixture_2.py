class TestLogin:

    def test_login_link(self,launcing_browser):
        launcing_browser.find_element('xpath', '//a[text()="Log in"]').click()
        time.sleep(2)

    def test_login_email(self,launcing_browser):
        launcing_browser.find_element('id','Email').send_keys('ram@123')
        time.sleep(2)
