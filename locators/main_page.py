from selenium.webdriver.common.by import By

class MainPageLocator:

    BUTTON_LOGIN_REGISTER = (By.XPATH, '//button[contains(@class, "buttonSecondary") and text()="Вход и регистрация"]')
    BUTTON_PLACE_AN_AD = (By.XPATH, '//button[contains(@class, "buttonPrimary") and text()="Разместить объявление"]')
    USER_ICON = (By.XPATH, '//button[@class="circleSmall"]')
    USERNAME = (By.XPATH, '//h3[text()="User."]')
    BUTTON_EXIT = (By.XPATH, '//button[normalize-space()="Выйти"]')
    MODAL_AUTH_REQUIRED_TITLE = (By.XPATH, '//h1[normalize-space()="Чтобы разместить объявление, авторизуйтесь"]')
