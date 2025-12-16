import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

class TestProducts:
    
    @pytest.fixture(autouse=True)
    def setup(self, driver, test_data):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(test_data["valid_user"], test_data["valid_password"])
    
    def test_products_page_displays_items(self, driver):
        products_page = ProductsPage(driver)
        product_count = products_page.get_product_count()
        assert product_count == 6
    
    def test_add_product_to_cart(self, driver):
        products_page = ProductsPage(driver)
        products_page.add_backpack_to_cart()
        cart_count = products_page.get_cart_count()
        assert cart_count == "1"