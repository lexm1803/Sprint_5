from selenium.webdriver.common.by import By

class RegWindowLocators:

    SIGN_UP_HEADER = (By.XPATH, '//h1[normalize-space()="Зарегистрироваться"]')
    FIELD_ENTER_MAIL = (By.XPATH, '//input[@name="email"]')
    FIELD_ENTER_PASSWORD = (By.XPATH, '//input[@name="password"]')
    PASSWORD_REPEAT_FIELD = (By.XPATH, '//input[@name="submitPassword"]')
    ERROR_BORDER_EMAIL_FIELD = (By.XPATH, '//div[contains(@class,"Error") and .//input[@name="email"]]')
    ERROR_BORDER_PASSWORD_FIELD = (By.XPATH, '//div[contains(@class,"Error") and .//input[@name="password"]]')
    BUTTON_CREATE_AN_ACCOUNT = (By.XPATH, '//button[contains(@class, "buttonPrimary") and text()="Создать аккаунт"]')
    BUTTON_HAVE_AN_ACCOUNT = (By.XPATH, '//button[contains(@class, "buttonSecondary") and text()="Уже есть аккаунт"]')
    ERROR_MESSAGE = (By.XPATH, '//span[normalize-space()="Ошибка"]')
    ERROR_BORDER_PASSWORD_REPETITION = (By.XPATH, '//div[contains(@class, "Error") and .//input[@name="submitPassword"]]')
    