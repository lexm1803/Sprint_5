import pytest
from utills.user_data import UserData
from pages.main_page import MainPage
from pages.auth_modal import AuthModal


class TestLogout:

    def test_logout_user(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_login()
        auth_modal = AuthModal(driver)

        user = UserData.demo()
        auth_modal.enter_email(user.email)
        auth_modal.enter_password(user.password)
        auth_modal.click_login()
        
        main_page.click_logout()

        main_page.wait_until_user_logged_out()

        assert not main_page.is_user_avatar_visible()
        assert not main_page.is_user_name_visible()
        assert main_page.is_button_login_visible()
