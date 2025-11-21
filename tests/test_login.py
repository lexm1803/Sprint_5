import pytest
from utills.user_data import UserData
from pages.main_page import MainPage
from pages.auth_modal import AuthModal


class TestLogin:
    
    def test_login_demo_user(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_login()
        auth_modal = AuthModal(driver)

        user = UserData.demo()
        auth_modal.enter_email(user.email)
        auth_modal.enter_password(user.password)
        auth_modal.click_login()

        assert main_page.is_user_avatar_visible()
        assert main_page.is_user_name_visible()
        assert main_page.get_user_name_text() == 'User.'
        assert not main_page.is_button_login_visible()

    def test_login_invalid_creds(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_login()
        auth_modal = AuthModal(driver)

        random_user = UserData.random_user()
        auth_modal.enter_email(random_user.email)
        auth_modal.enter_password(random_user.password)
        auth_modal.click_login()

        assert auth_modal.has_email_error()
        assert auth_modal.has_password_error()
        assert auth_modal.is_login_error_visible()
        assert auth_modal.get_login_error_text() == 'Логин или пароль неверны'