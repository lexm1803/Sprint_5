from .base_page import BasePage
from locators.profile_page import ProfilePage
from selenium.webdriver.support import expected_conditions as EC


class ProfilePageObj(BasePage):
    URL = "https://qa-desk.stand.praktikum-services.ru/profile"

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.presence_of_element_located(ProfilePage.TITLE_MY_ADS))

    def is_my_ads_title_visible(self):
        return self.is_element_present(ProfilePage.TITLE_MY_ADS)

    def get_my_ads_title_text(self):
        return self.get_text(ProfilePage.TITLE_MY_ADS)

    def get_all_ad_cards(self):
        return self.find_elements(ProfilePage.AD_CARD)

    def get_first_ad_title(self):
        if self.is_element_present(ProfilePage.TITLE_AD_CARD):
            return self.get_text(ProfilePage.TITLE_AD_CARD)
        return None

    def get_first_ad_city(self):
        if self.is_element_present(ProfilePage.CITY_AD_CARD):
            return self.get_text(ProfilePage.CITY_AD_CARD)
        return None

    def get_first_ad_price(self):
        if self.is_element_present(ProfilePage.PRICE_AD_CARD):
            return self.get_text(ProfilePage.PRICE_AD_CARD)
        return None
