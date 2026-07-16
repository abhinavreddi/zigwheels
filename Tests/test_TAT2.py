from Pages.EMI_calculator import emi_cal
from Utils.excel_reader import ExcelUtils
from Utils.driver_setup import driver


EXCEL_FILE = r"TestData/EMI_Data.xlsx"


def test_emi_calculator():

    page = emi_cal(driver)

    excel = ExcelUtils(EXCEL_FILE)

    test_data = excel.get_test_data()

    for row_num, make, model, variant in test_data:

        try:
            print(
                f"\nProcessing -> "
                f"{make} | {model} | {variant}"
            )

            page.open_emi_page()

            page.search(
                make,
                model,
                variant
            )

            result = page.get_emi_details()

            excel.write_result(

                row_num,
                result["ex_showroom"],
                result["loan_amount"],
                result["down_payment"],
                result["monthly_emi"],
                result["insurance"]
            )

            print(
                f"PASS -> "
                f"{make} | {model} | {variant}"
            )

        except Exception as e:

            excel.write_result(





                
                row_num,
                "FAILED",
                "FAILED",
                "FAILED",
                "FAILED",
                "FAILED"
            )

            print(
                f"FAIL -> "
                f"{make} | {model} | {variant}"
            )

            print(str(e))

    driver.quit()