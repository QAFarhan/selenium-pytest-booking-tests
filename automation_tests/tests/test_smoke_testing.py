
import pytest
from automation_tests.pages.landing_page import LandingPage # Assuming smoke tests start from landing page
from automation_tests.utils.excel_reader import get_test_data, TEST_DATA_PATH

EXCEL_PATH = TEST_DATA_PATH

@pytest.mark.parametrize("test_case", get_test_data(EXCEL_PATH, "Smoke Testing"))
def test_smoke_test_cases(setup_browser, test_case):
    driver = setup_browser
    landing_page = LandingPage(driver)
    landing_page.open()
    
    # Example: Verify title based on test case data
    expected_title = test_case.get("Expected Page Title")
    if expected_title:
        assert landing_page.get_title() == expected_title, f"Expected title {expected_title}, but got {landing_page.get_title()}"

    # Add more assertions and actions based on your smoke test cases
    # You will need to add more page objects and methods as you analyze the test cases


