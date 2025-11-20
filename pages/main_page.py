from .base_page import BasePage
from locators.main_page import MainPageLocator
from selenium.webdriver.support import expected_conditions as EC


class MainPage(BasePage):

    URL = 'https://qa-desk.stand.praktikum-services.ru/'

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.presence_of_element_located(
            MainPageLocator.BUTTON_LOGIN_REGISTER))
        
    def click_login(self):
        self.click(MainPageLocator.BUTTON_LOGIN_REGISTER)
        from pages.auth_modal_pages import AuthModalPages
        return AuthModalPages(self.driver)
    
    def click_place_ad(self):
        self.click(MainPageLocator.BUTTON_PLACE_AN_AD)

    def click_user_avatar(self):
        self.click(MainPageLocator.USER_ICON)
    
    def click_logout(self):
        self.click(MainPageLocator.BUTTON_EXIT)

    def is_user_avatar_visible(self):
        return self.is_element_present(MainPageLocator.USER_ICON)
    
    def is_user_name_visible(self):
        return self.is_element_present(MainPageLocator.USERNAME)
    
    def is_logout_button_visible(self):
        return self.is_element_present(MainPageLocator.BUTTON_EXIT)
    
    def is_button_login_visible(self):
        return self.is_element_present(MainPageLocator.BUTTON_LOGIN_REGISTER)
        
    def is_auth_recuired_modal_visible(self):
        return self.is_element_present(MainPageLocator.MODAL_AUTH_REQUIRED_TITLE)
    
    def get_user_name_text(self):
        return self.get_text(MainPageLocator.USERNAME)
    
    def get_auth_modal_title(self):
        return self.get_text(MainPageLocator.MODAL_AUTH_REQUIRED_TITLE)
    