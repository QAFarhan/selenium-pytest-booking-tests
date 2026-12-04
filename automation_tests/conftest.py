
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import tempfile
import shutil
import logging

logging.basicConfig(level=logging.INFO)

@pytest.fixture(scope='function')
def setup_browser():
    driver = None
    user_data_dir = None
    try:
        options = Options()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        # Create a temporary directory for user data
        user_data_dir = tempfile.mkdtemp()
        options.add_argument(f'--user-data-dir={user_data_dir}')

        # Explicitly set the path to the latest ChromeDriver
        chrome_driver_path = ChromeDriverManager().install()
        logging.info(f"Using ChromeDriver from: {chrome_driver_path}")
        service = Service(executable_path=chrome_driver_path)
        
        driver = webdriver.Chrome(service=service, options=options)
        driver.maximize_window()
        yield driver
    finally:
        if driver:
            driver.quit()
        # Clean up the temporary user data directory
        if user_data_dir:
            shutil.rmtree(user_data_dir)


