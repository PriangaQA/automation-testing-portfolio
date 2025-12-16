import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver():
    """Setup and teardown browser for each test"""
    
    # Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Let Selenium Manager handle the driver automatically
    driver = webdriver.Chrome(options=chrome_options)
    
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()

@pytest.fixture(scope="session")
def test_data():
    """Test data fixture"""
    return {
        "valid_user": "standard_user",
        "valid_password": "secret_sauce",
        "locked_user": "locked_out_user",
        "base_url": "https://www.saucedemo.com"
    }