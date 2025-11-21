from selenium.webdriver.common.by import By

class AuthWindowLocators:

    LOGIN_HEADER = (By.XPATH, '//h1[normalize-space()="Войти"]')
    FIELD_ENTER_MAIL = (By.XPATH, '//input[@name="email"]')
    FIELD_ENTER_PASSWORD = (By.XPATH, '//input[@name="password"]')
    BUTTON_LOG_IN = (By.XPATH, '//button[contains(@class, "buttonPrimary") and text()="Войти"]')
    BUTTON_NO_ACCOUNT = (By.XPATH, '//button[contains(@class, "buttonSecondary") and text()="Нет аккаунта"]')
    ERROR_BORDER_EMAIL_FIELD = (By.XPATH, '//div[contains(@class,"Error") and .//input[@name="email"]]')
    ERROR_BORDER_PASSWORD_FIELD = (By.XPATH, '//div[contains(@class,"Error") and .//input[@name="password"]]')
    ERROR_AUTHORIZATION_MESSAGE = (By.XPATH, '//span[normalize-space()="Логин или пароль неверны"]')
    ERROR_NO_ACCOUNT = (By.XPATH, '//button[contains(@class, "buttonSecondary") and text()="Нет аккаунта"]')