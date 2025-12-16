from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductsPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ADD_TO_CART_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    
    def is_page_loaded(self):
        return self.is_element_visible(self.PAGE_TITLE)
    
    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)
    
    def add_backpack_to_cart(self):
        self.click_element(self.ADD_TO_CART_BACKPACK)
    
    def get_cart_count(self):
        if self.is_element_visible(self.CART_BADGE, timeout=2):
            return self.get_text(self.CART_BADGE)
        return "0"
    
    def get_product_count(self):
        products = self.driver.find_elements(*self.INVENTORY_ITEMS)
        return len(products)