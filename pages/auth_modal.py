from .base_page import BasePage
from locators.authorization_window import AuthWindowLocators
from locators.registration_window import RegWindowLocators


class AuthModal(BasePage):

    # Локаторы формы входа
    _LOGIN_HEADER = AuthWindowLocators.LOGIN_HEADER
    _FIELD_EMAIL = AuthWindowLocators.FIELD_ENTER_MAIL
    _FIELD_PASSWORD = AuthWindowLocators.FIELD_ENTER_PASSWORD
    _BUTTON_LOGIN = AuthWindowLocators.BUTTON_LOG_IN
    _BUTTON_NO_ACCOUNT = AuthWindowLocators.BUTTON_NO_ACCOUNT
    _ERROR_EMAIL = AuthWindowLocators.ERROR_BORDER_EMAIL_FIELD
    _ERROR_PASSWORD = AuthWindowLocators.ERROR_BORDER_PASSWORD_FIELD
    _ERROR_MESSAGE_LOGIN = AuthWindowLocators.ERROR_AUTHORIZATION_MESSAGE

    # Локаторы формы регистрации
    _REG_HEADER = RegWindowLocators.SIGN_UP_HEADER
    _FIELD_PASSWORD_REPEAT = RegWindowLocators.PASSWORD_REPEAT_FIELD
    _BUTTON_REGISTER = RegWindowLocators.BUTTON_CREATE_AN_ACCOUNT
    _BUTTON_HAVE_ACCOUNT = RegWindowLocators.BUTTON_HAVE_AN_ACCOUNT
    _ERROR_PASSWORD_REPEAT = RegWindowLocators.ERROR_BORDER_PASSWORD_REPETITION
    _ERROR_MESSAGE_REG = RegWindowLocators.ERROR_MESSAGE

    def __init__(self, driver):
        super().__init__(driver)
        self.wait.until(
            lambda _: self.is_element_present(self._LOGIN_HEADER, timeout=0) or
                      self.is_element_present(self._REG_HEADER, timeout=0)
        )

    def enter_email(self, email):
        self.send_keys(self._FIELD_EMAIL, email)

    def enter_password(self, password):
        self.send_keys(self._FIELD_PASSWORD, password)

    def enter_password_repeat(self, password):
        self.send_keys(self._FIELD_PASSWORD_REPEAT, password)

    def click_no_account(self):
        if self.is_element_present(self._BUTTON_NO_ACCOUNT, timeout=3):
            self.click(self._BUTTON_NO_ACCOUNT)
            self.wait.until(lambda _: self.is_element_present(self._REG_HEADER, timeout=0))
        return self

    def click_have_account(self):
        if self.is_element_present(self._BUTTON_HAVE_ACCOUNT, timeout=3):
            self.click(self._BUTTON_HAVE_ACCOUNT)
            self.wait.until(lambda _: self.is_element_present(self._LOGIN_HEADER, timeout=0))
        return self

    def click_login(self):
        self.click(self._BUTTON_LOGIN)

    def click_register(self):
        self.click(self._BUTTON_REGISTER)

    def has_email_error(self):
        return (
            self.is_element_present(self._ERROR_EMAIL) or
            self.is_element_present(RegWindowLocators.ERROR_BORDER_EMAIL_FIELD)
        )

    def has_password_error(self):
        return (
            self.is_element_present(self._ERROR_PASSWORD) or
            self.is_element_present(RegWindowLocators.ERROR_BORDER_PASSWORD_FIELD)
        )

    def has_password_repeat_error(self):
        return self.is_element_present(self._ERROR_PASSWORD_REPEAT)

    def is_login_error_visible(self):
        return self.is_element_present(self._ERROR_MESSAGE_LOGIN)

    def is_reg_error_visible(self):
        return self.is_element_present(self._ERROR_MESSAGE_REG)

    def get_login_error_text(self):
        return self.get_text(self._ERROR_MESSAGE_LOGIN)

    def get_reg_error_text(self):
        return self.get_text(self._ERROR_MESSAGE_REG)

    def is_on_login_form(self):
        return self.is_element_present(self._LOGIN_HEADER, timeout=2)

    def is_on_reg_form(self):
        return self.is_element_present(self._REG_HEADER, timeout=2)