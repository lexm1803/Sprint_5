import pytest
from utills.user_data import UserData
from pages.main_page import MainPage


class TestLogin:
    
    def test_login_demo_user(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        auth_modal = main_page.click_login()

        user = UserData.demo()

        auth_modal.enter_mail(user.email)
        auth_modal.enter_password(user.password)

        auth_modal.click_login_button()

        assert main_page.is_user_avatar_visible()
        assert main_page.is_user_name_visible()
        assert main_page.get_user_name_text() == 'User.'
        assert not main_page.is_button_login_visible()

    def test_login_invalid_creds(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        auth_modal = main_page.click_login()
        random_user = UserData.random_user()

        auth_modal.enter_mail(random_user.email)
        auth_modal.enter_password(random_user.password)

        auth_modal.click_login_button()

        assert auth_modal.has_email_error()
        assert auth_modal.has_password_error()
        assert auth_modal.is_error_message_visible()
        assert auth_modal.get_error_message_text() == 'Логин или пароль неверны'