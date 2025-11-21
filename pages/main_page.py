from .base_page import BasePage
from locators.main_page import MainPageLocator
from locators.authorization_window import AuthWindowLocators
from locators.registration_window import RegWindowLocators


class MainPage(BasePage):

    _BUTTON_LOGIN_REGISTER = MainPageLocator.BUTTON_LOGIN_REGISTER
    _BUTTON_PLACE_AN_AD = MainPageLocator.BUTTON_PLACE_AN_AD
    _USER_ICON = MainPageLocator.USER_ICON
    _USERNAME = MainPageLocator.USERNAME
    _BUTTON_EXIT = MainPageLocator.BUTTON_EXIT
    _MODAL_AUTH_REQUIRED_TITLE = MainPageLocator.MODAL_AUTH_REQUIRED_TITLE

    URL = 'https://qa-desk.stand.praktikum-services.ru/'

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(lambda _: self.is_element_present(self._BUTTON_LOGIN_REGISTER, timeout=0))
        
    def click_login(self):
        self.click(self._BUTTON_LOGIN_REGISTER)
        self.wait.until(
            lambda _: (
                self.is_element_present(AuthWindowLocators.LOGIN_HEADER, timeout=0) or
                self.is_element_present(RegWindowLocators.SIGN_UP_HEADER, timeout=0)
            )
        )
        return self
    
    def click_place_ad(self):
        self.click(self._BUTTON_PLACE_AN_AD)

    def click_user_avatar(self):
        self.click(self._USER_ICON)
    
    def click_logout(self):
        self.click(self._BUTTON_EXIT)

    def is_user_avatar_visible(self):
        return self.is_element_present(self._USER_ICON)
    
    def is_user_name_visible(self):
        return self.is_element_present(self._USERNAME)
    
    def is_logout_button_visible(self):
        return self.is_element_present(self._BUTTON_EXIT)
    
    def is_button_login_visible(self):
        return self.is_element_present(self._BUTTON_LOGIN_REGISTER)
        
    def is_auth_recuired_modal_visible(self):
        return self.is_element_present(self._MODAL_AUTH_REQUIRED_TITLE)
    
    def get_user_name_text(self):
        return self.get_text(self._USERNAME)
    
    def get_auth_modal_title(self):
        return self.get_text(self._MODAL_AUTH_REQUIRED_TITLE)
    
    def wait_until_user_logged_in(self):
        self.wait.until(lambda _: self.is_user_avatar_visible())

    def wait_until_user_logged_out(self):
        self.wait.until(lambda _: not self.is_user_avatar_visible())
    