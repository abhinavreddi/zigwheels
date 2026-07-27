from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException
)



class CompareBikes:

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(
            driver,
            30
        )

    def open_compare(self):

        self.driver.get(
            "https://www.zigwheels.com/bikes/comparison"
        )

    def js_click_retry(self, xpath):

        last_exception = None

        for _ in range(5):

            try:

                element = self.wait.until(
                    EC.presence_of_element_located(
                        (
                            By.XPATH,
                            xpath
                        )
                    )
                )

                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});",
                    element
                )

                self.driver.execute_script(
                    "arguments[0].click();",
                    element
                )

                return

            except StaleElementReferenceException as e:

                last_exception = e

        raise last_exception

    def select_bike(
            self,
            bike_name
    ):

        model_box = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.ID,
                    "modelSearch-cm"
                )
            )
        )

        model_box.clear()

        model_box.send_keys(
            bike_name
        )

        bike_xpath = (
            f"//*[@id='modelDropDownList-cm']//*[contains(text(),'{bike_name}')]"
        )

        self.js_click_retry(
            bike_xpath
        )

        print(
            f"{bike_name} Selected"
        )

    def select_variant(
            self,
            variant_name
    ):

        variant_box = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.ID,
                    "variantSearch-cm"
                )
            )
        )

        variant_box.clear()

        variant_box.send_keys(
            variant_name
        )

        variant_xpath = (
            f"//*[@id='variantDropDownList-cm']//*[contains(text(),'{variant_name}')]"
        )

        self.js_click_retry(
            variant_xpath
        )

        print(
            f"{variant_name} Variant Selected"
        )

    def add_bike(
            self,
            button_id,
            bike_name,
            variant_name
    ):

        self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.ID,
                    button_id
                )
            )
        ).click()

        self.select_bike(
            bike_name
        )

        self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.ID,
                    "variantSearch-cm"
                )
            )
        )

        self.select_variant(
            variant_name
        )

    def AddBike1(
            self,
            bike_name,
            variant_name
    ):

        self.add_bike(
            "addCar1",
            bike_name,
            variant_name
        )

    def AddBike2(
            self,
            bike_name,
            variant_name
    ):

        self.add_bike(
            "addCar2",
            bike_name,
            variant_name
        )

    def compare_both(self):

        compare_button = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//a[@href='javascript:void(0)']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            compare_button
        )

    def get_error_message(self):

        possible_xpaths = [

            "//*[contains(text(),'different')]",

            "//*[contains(text(),'variant')]",

            "//*[contains(text(),'select')]",

            "//*[contains(text(),'Compare')]",

            "//*[contains(@class,'error')]",

            "//*[contains(@class,'alert')]"
        ]

        for xpath in possible_xpaths:

            try:

                return self.wait.until(
                    EC.visibility_of_element_located(
                        (
                            By.XPATH,
                            xpath
                        )
                    )
                ).text

            except TimeoutException:

                continue

        return "No error message found"

    def take_screenshot(
            self,
            file_name
    ):

        self.driver.save_screenshot(
            file_name
        )

    def close(self):

        self.driver.quit()