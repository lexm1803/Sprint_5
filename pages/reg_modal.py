from .base_page import BasePage
from locators.registration_window import RegWindowLocators
from selenium.webdriver.support import expected_conditions as EC


class RegModal(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.wait.until(EC.presence_of_element_located(RegWindowLocators.SIGN_UP_HEADER))

    def enter_mail(self, email):
        self.send_keys(RegWindowLocators.FIELD_ENTER_MAIL, email)

    def enter_password(self, password):
        self.send_keys(RegWindowLocators.FIELD_ENTER_PASSWORD, password)

    def enter_password_repeat(self, password):
        self.send_keys(RegWindowLocators.PASSWORD_REPEAT_FIELD, password)

    def click_create_accout(self):
        self.click(RegWindowLocators.BUTTON_CREATE_AN_ACCOUNT)

    def click_have_account(self):
        self.click(RegWindowLocators.BUTTON_HAVE_AN_ACCOUNT)
        self.wait.until(EC.presence_of_element_located(
            ("xpath", '//h1[normalize-space()="Войти"]')
            ))
        from pages.auth_modal_pages import AuthModalPages
        return AuthModalPages(self.driver)

    def has_email_error(self):
        return self.is_element_present(RegWindowLocators.ERROR_BORDER_EMAIL_FIELD)
    
    def has_password_error(self):
        return self.is_element_present(RegWindowLocators.ERROR_BORDER_PASSWORD_FIELD)
    
    def has_password_repetition_error(self):
        return self.is_element_present(RegWindowLocators.ERROR_BORDER_PASSWORD_REPETITION)
    
    def is_error_message_visible(self):
        return self.is_element_present(RegWindowLocators.ERROR_MESSAGE)
    
    def get_error_message_text(self):
        return self.get_text(RegWindowLocators.ERROR_MESSAGE)
    