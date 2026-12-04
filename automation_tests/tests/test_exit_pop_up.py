
import pytest
from automation_tests.pages.landing_page import LandingPage
from automation_tests.utils.excel_reader import get_test_data, TEST_DATA_PATH

EXCEL_PATH = TEST_DATA_PATH

@pytest.mark.parametrize("test_case", get_test_data(EXCEL_PATH, "Exit Pop up"))
def test_exit_pop_up(setup_browser, test_case):
    driver = setup_browser
    landing_page = LandingPage(driver)
    landing_page.open()

    # This is a placeholder. Implement exit pop-up specific tests here.
    # This might involve simulating an exit intent and verifying the pop-up appearance and functionality.

    # Add assertions based on the expected results from your test case sheet.


