from .base_page import BasePage
from locators.creating_an_ad import CreatingAnAd
from selenium.webdriver.support import expected_conditions as EC


class CreateAdPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.wait.until(EC.presence_of_element_located(CreatingAnAd.TITLE_AD))

    def enter_title(self, title):
        self.send_keys(CreatingAnAd.AD_NAME_FIELD, title)

    def enter_description(self, description):
        self.send_keys(CreatingAnAd.PRODUCT_DESCRIPTION, description)

    def enter_price(self, price):
        self.send_keys(CreatingAnAd.PRODUCT_PRICE, str(price))

    def select_category(self, category_name="Книги"):
        self.click(CreatingAnAd.CATEGORY_SELECTION)
        if category_name == "Книги":
            self.click(CreatingAnAd.CATEGORY_BOOK)
        else:
            raise NotImplementedError()

    def select_city(self, city_name="Москва"):
        self.click(CreatingAnAd.CITYS)
        if city_name == "Москва":
            self.click(CreatingAnAd.CITY_MOSKOW)
        else:
            raise NotImplementedError()

    def select_condition_used(self):
        self.click(CreatingAnAd.PRODUCT_USED)

    def click_publish(self):
        button = self.wait.until(
            EC.element_to_be_clickable(CreatingAnAd.PRODUCT_PUBLICATION)
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        self.driver.execute_script("arguments[0].click();", button)
