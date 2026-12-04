
import pytest
from automation_tests.pages.landing_page import LandingPage
from automation_tests.utils.excel_reader import get_test_data, TEST_DATA_PATH

EXCEL_PATH = TEST_DATA_PATH

@pytest.mark.parametrize("test_case", get_test_data(EXCEL_PATH, "Booking "))
def test_booking_flow(setup_browser, test_case):
    driver = setup_browser
    landing_page = LandingPage(driver)
    landing_page.open()

    # This is a placeholder. Implement general booking flow here.
    # This might involve searching for an event, selecting tickets, proceeding to checkout, etc.

    # Add assertions based on the expected results from your test case sheet.


