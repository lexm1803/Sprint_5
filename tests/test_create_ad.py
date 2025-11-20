import pytest
from utills.user_data import UserData
from pages.main_page import MainPage
from pages.profile_page import ProfilePageObj
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page import MainPageLocator
from locators.creating_an_ad import CreatingAnAd


class TestCreateAd:

    def test_create_ad_unauthorized(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        main_page.click_place_ad()

        assert main_page.is_auth_recuired_modal_visible()
        assert main_page.get_auth_modal_title() == 'Чтобы разместить объявление, авторизуйтесь'

    def test_create_ad(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        auth_modal = main_page.click_login()

        user = UserData.demo()

        auth_modal.enter_mail(user.email)
        auth_modal.enter_password(user.password)

        auth_modal.click_login_button()

        main_page.wait.until(EC.presence_of_element_located(MainPageLocator.USER_ICON))

        main_page.click_place_ad()

        from pages.create_ad_page import CreateAdPage

        creating_page = CreateAdPage(driver)

        creating_page.enter_title('Название товара')
        creating_page.enter_description('Описание товара')
        creating_page.enter_price(100)
        creating_page.select_category()
        creating_page.select_city()
        creating_page.select_condition_used()

        creating_page.wait.until(EC.presence_of_element_located(CreatingAnAd.PRODUCT_PUBLICATION))

        creating_page.click_publish()

        profile = ProfilePageObj(driver)
        
        profile.open()

        ads = profile.get_all_ad_cards()
        
        assert len(ads) > 0, "Нет объявлений в профиле"
        assert profile.get_first_ad_price() == '100 ₽'
        assert profile.get_first_ad_city() == 'Москва'
        assert profile.get_first_ad_title() == 'Название товара'
