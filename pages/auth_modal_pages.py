from .base_page import BasePage
from locators.authorization_window import AuthWindowLocators
from selenium.webdriver.support import expected_conditions as EC


class AuthModalPages(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.wait.until(EC.presence_of_element_located(AuthWindowLocators.LOGIN_HEADER))

    def enter_mail(self, email):
        self.send_keys(AuthWindowLocators.FIELD_ENTER_MAIL, email)

    def enter_password(self, password):
        self.send_keys(AuthWindowLocators.FIELD_ENTER_PASSWORD, password)

    def click_login_button(self):
        self.click(AuthWindowLocators.BUTTON_LOG_IN)

    def click_no_account_button(self):
        self.click(AuthWindowLocators.BUTTON_NO_ACCOUNT)
        self.wait.until(EC.presence_of_element_located(
            ("xpath", '//h1[normalize-space()="Зарегистрироваться"]')
            ))
        from pages.reg_modal import RegModal
        return RegModal(self.driver)

    def has_email_error(self):
        return self.is_element_present(AuthWindowLocators.ERROR_BORDER_EMAIL_FIELD)
    
    def has_password_error(self):
        return self.is_element_present(AuthWindowLocators.ERROR_BORDER_PASSWORD_FIELD)
    
    def is_error_message_visible(self):
        return self.is_element_present(AuthWindowLocators.ERROR_AUTHORIZATION_MESSAGE)
    
    def get_error_message_text(self):
        return self.get_text(AuthWindowLocators.ERROR_AUTHORIZATION_MESSAGE)
    