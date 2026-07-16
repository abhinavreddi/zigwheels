from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class emi_cal:

    def __init__(self, driver):
        self.driver = driver

    def open_emi_page(self):

        self.driver.get("https://www.zigwheels.com/bikes/emi-calculator")

        WebDriverWait(self.driver, 20).until(
            EC.presence_of_element_located((By.ID, "makeId"))
        )

    def select_dropdown_value(self, dropdown_id, value):

        dropdown = WebDriverWait(self.driver, 20).until(
            EC.presence_of_element_located((By.ID, dropdown_id))
        )

        select = Select(dropdown)

        found = False

        for option in select.options:

            option_text = option.text.strip()

            if option_text.lower() == value.strip().lower():

                select.select_by_visible_text(option_text)

                found = True
                break

        if not found:

            print(f"\nAvailable values in {dropdown_id}")

            for option in select.options:
                print(option.text)

            raise Exception(
                f"{value} not found in dropdown {dropdown_id}"
            )

    def search(self, make, model, variant):

        self.select_dropdown_value("makeId", make)

        WebDriverWait(self.driver, 20).until(
            lambda d: len(
                Select(
                    d.find_element(By.ID, "modelId")
                ).options
            ) > 1
        )

        self.select_dropdown_value("modelId", model)

        WebDriverWait(self.driver, 20).until(
            lambda d: len(
                Select(
                    d.find_element(By.ID, "variantId")
                ).options
            ) > 1
        )

        self.select_dropdown_value("variantId", variant)

        submit_btn = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//input[@type='Submit']")
            )
        )

        submit_btn.click()

    def get_value(self, label):

        xpath = f"""
        //div[contains(normalize-space(),'{label}')]
        /following-sibling::div[1]//span[@class='b']
        """

        return WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                (By.XPATH, xpath)
            )
        ).text.strip()

    def get_emi_details(self):

        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//div[contains(text(),'Ex-showroom')]"
                )
            )
        )

        return {

            "ex_showroom": self.get_value("Ex-showroom"),

            "loan_amount": self.get_value("Loan amount"),

            "down_payment": self.get_value("Down payment"),

            "monthly_emi": self.get_value("Monthy EMI"),

            "insurance": self.get_value("Inurance")
        }