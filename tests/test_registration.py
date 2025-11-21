import pytest
from utills.user_data import UserData
from pages.main_page import MainPage
from pages.auth_modal import AuthModal


class TestRegistration:

    def test_register_new_user(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_login()
        auth_modal = AuthModal(driver)
        
        auth_modal.click_no_account()
        user = UserData.random_user()

        auth_modal.enter_email(user.email)
        auth_modal.enter_password(user.password)
        auth_modal.enter_password_repeat(user.password)
        auth_modal.click_register()

        assert main_page.is_user_avatar_visible()
        assert main_page.is_user_name_visible()
        assert main_page.get_user_name_text() == 'User.'
        assert not main_page.is_button_login_visible()

    def test_register_invalid_email(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_login()
        auth_modal = AuthModal(driver)

        auth_modal.click_no_account()
        auth_modal.enter_email('invalid_email')
        auth_modal.enter_password('qwerty1111')
        auth_modal.enter_password_repeat('qwerty1111')
        auth_modal.click_register()

        assert auth_modal.has_email_error()
        assert auth_modal.has_password_error()
        assert auth_modal.has_password_repeat_error()
        assert auth_modal.get_reg_error_text() == 'Ошибка'

    def test_register_existing_user(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_login()
        auth_modal = AuthModal(driver)

        auth_modal.click_no_account()
        user = UserData.demo()
        auth_modal.enter_email(user.email)
        auth_modal.enter_password(user.password)
        auth_modal.enter_password_repeat(user.password)
        auth_modal.click_register()

        assert auth_modal.has_email_error()
        assert auth_modal.has_password_error()
        assert auth_modal.has_password_repeat_error()
        assert auth_modal.get_reg_error_text() == 'Ошибка'