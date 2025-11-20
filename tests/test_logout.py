import pytest
from utills.user_data import UserData
from pages.main_page import MainPage
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page import MainPageLocator


class TestLogout:

    def test_logout_user(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        auth_modal = main_page.click_login()

        user = UserData.demo()

        auth_modal.enter_mail(user.email)
        auth_modal.enter_password(user.password)

        auth_modal.click_login_button()

        main_page.wait.until(EC.presence_of_element_located(MainPageLocator.USER_ICON))
        
        main_page.click_logout()

        main_page.wait.until(EC.presence_of_element_located(MainPageLocator.BUTTON_LOGIN_REGISTER))

        assert not main_page.is_user_avatar_visible()
        assert not main_page.is_user_name_visible()
        assert main_page.is_button_login_visible()


