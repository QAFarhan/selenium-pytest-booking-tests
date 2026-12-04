
import pytest
from automation_tests.pages.landing_page import LandingPage
from automation_tests.utils.excel_reader import get_test_data, TEST_DATA_PATH

EXCEL_PATH = TEST_DATA_PATH

@pytest.mark.parametrize("test_case", get_test_data(EXCEL_PATH, "Landing Page"))
def test_landing_page_elements(setup_browser, test_case):
    driver = setup_browser
    landing_page = LandingPage(driver)
    landing_page.open()
    
    # Example: Verify title
    expected_title = test_case.get("Expected Page Title")
    if expected_title:
        assert landing_page.get_title() == expected_title, f"Expected title {expected_title}, but got {landing_page.get_title()}"

    # Add more assertions based on your test case data
    # For example, if your test case sheet has a column 'Verify Login Button Present'
    # if test_case.get("Verify Login Button Present") == "Yes":
    #     assert landing_page.find_element(landing_page.LOGIN_BUTTON).is_displayed()


    


