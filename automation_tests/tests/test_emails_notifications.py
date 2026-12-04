
import pytest
from automation_tests.pages.landing_page import LandingPage
from automation_tests.utils.excel_reader import get_test_data, TEST_DATA_PATH

EXCEL_PATH = TEST_DATA_PATH

@pytest.mark.parametrize("test_case", get_test_data(EXCEL_PATH, "Emails Notifications "))
def test_emails_notifications(setup_browser, test_case):
    driver = setup_browser
    landing_page = LandingPage(driver)
    landing_page.open()

    # This is a placeholder. Implement email notification specific tests here.
    # This might involve triggering an action that sends an email (e.g., booking confirmation, password reset)
    # and then verifying the email content or delivery (this would typically require an email testing service or mock).

    # Add assertions based on the expected results from your test case sheet.


