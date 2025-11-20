import pytest
from utills.user_data import UserData
from pages.main_page import MainPage


class TestRegistration:

    def test_register_new_user(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        auth_modal = main_page.click_login()
        reg_modal = auth_modal.click_no_account_button()
        
        user = UserData.random_user()

        reg_modal.enter_mail(user.email)
        reg_modal.enter_password(user.password)
        reg_modal.enter_password_repeat(user.password)

        reg_modal.click_create_accout()

        assert main_page.is_user_avatar_visible()
        assert main_page.is_user_name_visible()
        assert main_page.get_user_name_text() == 'User.'
        assert not main_page.is_button_login_visible()

    def test_register_invalid_email(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        auth_modal = main_page.click_login()
        reg_modal = auth_modal.click_no_account_button()
        
        reg_modal.enter_mail('invalid_email')
        reg_modal.enter_password('qwerty1111')
        reg_modal.enter_password_repeat('qwerty1111')

        reg_modal.click_create_accout()

        assert reg_modal.has_email_error()
        assert reg_modal.has_password_error()
        assert reg_modal.has_password_repetition_error()
        assert reg_modal.get_error_message_text() == 'Ошибка'

    def test_register_existing_user(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        auth_modal = main_page.click_login()
        reg_modal = auth_modal.click_no_account_button()

        user = UserData.demo()
                
        reg_modal.enter_mail(user.email)
        reg_modal.enter_password(user.password)
        reg_modal.enter_password_repeat(user.password)

        reg_modal.click_create_accout()

        assert reg_modal.has_email_error()
        assert reg_modal.has_password_error()
        assert reg_modal.has_password_repetition_error()
        assert reg_modal.get_error_message_text() == 'Ошибка'