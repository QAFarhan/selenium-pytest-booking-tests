
from selenium.webdriver.common.by import By
from automation_tests.pages.base_page import BasePage
from automation_tests.config import BASE_URL

class LandingPage(BasePage):
    URL = BASE_URL
    
    # Locators
    LOGIN_BUTTON = (By.XPATH, "//a[contains(text(), 'Login')]")
    SIGNUP_BUTTON = (By.XPATH, "//a[contains(text(), 'Sign Up')]")
    
    def __init__(self, driver):
        super().__init__(driver)
        
    def open(self):
        self.go_to_url(self.URL)
        
    def click_login(self):
        self.click_element(self.LOGIN_BUTTON)
        
    def click_signup(self):
        self.click_element(self.SIGNUP_BUTTON)


