
import pytest
from automation_tests.pages.landing_page import LandingPage # Assuming booking starts from landing page
from automation_tests.utils.excel_reader import get_test_data, TEST_DATA_PATH

EXCEL_PATH = TEST_DATA_PATH

@pytest.mark.parametrize("test_case", get_test_data(EXCEL_PATH, "Booking With Guest User"))
def test_booking_with_guest_user(setup_browser, test_case):
    driver = setup_browser
    landing_page = LandingPage(driver)
    landing_page.open()

    # This is a placeholder. You will need to implement the actual booking flow for guest users here.
    # For example, if your test case has columns like 'Event Name', 'Quantity', 'Guest Email':
    # event_name = test_case.get("Event Name")
    # quantity = test_case.get("Quantity")
    # guest_email = test_case.get("Guest Email")

    # You would then navigate to the event, select quantity, proceed to checkout as guest, and fill in details.

    # Add assertions based on the expected results from your test case sheet.
    # For example, if your test case has an 'Expected Confirmation Message' column:
    # expected_confirmation = test_case.get("Expected Confirmation Message")
    # assert expected_confirmation in driver.page_source


