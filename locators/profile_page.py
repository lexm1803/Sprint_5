from selenium.webdriver.common.by import By

class ProfilePage:

    TITLE_MY_ADS = (By.XPATH, '//h1[normalize-space()="Мои объявления"]')
    AD_CARD = (By.XPATH, '//div[@class="card"]')
    TITLE_AD_CARD = (By.XPATH, '//div[@class="card"]//div[@class="about"]/h2')
    CITY_AD_CARD = (By.XPATH, '//div[@class="card"]//h3[@class="h3"]')
    PRICE_AD_CARD = (By.XPATH, '//div[@class="card"]//div[@class="price"]/h2')
    EDITING_AD_CARD = (By.XPATH, '//div[@class="card"]//button[@class="editButton"]')