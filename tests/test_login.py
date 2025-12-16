import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

class TestLogin:
    
    def test_successful_login(self, driver, test_data):
        login_page = LoginPage(driver)
        products_page = ProductsPage(driver)
        
        login_page.open()
        login_page.login(test_data["valid_user"], test_data["valid_password"])
        
        assert products_page.is_page_loaded()
        assert products_page.get_page_title() == "Products"
    
    def test_login_with_invalid_credentials(self, driver, test_data):
        login_page = LoginPage(driver)
        
        login_page.open()
        login_page.login("invalid_user", "wrong_password")
        
        assert login_page.is_error_displayed()
        error_text = login_page.get_error_message()
        assert "Username and password do not match" in error_text
    
    def test_login_with_empty_credentials(self, driver, test_data):
        login_page = LoginPage(driver)
        
        login_page.open()
        login_page.login("", "")
        
        assert login_page.is_error_displayed()