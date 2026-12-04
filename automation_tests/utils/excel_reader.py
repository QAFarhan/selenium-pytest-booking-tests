import os

import pandas as pd

# Regression spreadsheet with one sheet per feature area.
# Set its location with the TEST_DATA_PATH environment variable.
TEST_DATA_PATH = os.environ.get("TEST_DATA_PATH", "data/regression_suite.xlsx")


def get_test_data(excel_path, sheet_name):
    """Return the rows of one sheet as a list of dicts.

    Returns an empty list when the spreadsheet is missing, so pytest
    skips the parametrized tests instead of failing collection.
    """
    if not os.path.exists(excel_path):
        return []
    df = pd.read_excel(excel_path, sheet_name=sheet_name)
    return df.to_dict(orient="records")


def get_all_sheet_names(excel_path):
    xls = pd.ExcelFile(excel_path)
    return xls.sheet_names
