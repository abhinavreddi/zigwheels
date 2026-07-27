from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CreateReview:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def write_review(self):
        review_btn = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//section[@id='user-reviews']//a"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            review_btn
        )

        self.driver.execute_script(
            "arguments[0].click();",
            review_btn
        )

        search_box = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "modelSearch")
            )
        )

        search_box.clear()
        search_box.send_keys("hero")

        bike = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//div[@id='modelDropDownList']//*[contains(text(),'Hero Splendor Plus')]"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            bike
        )

        title = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "review_heading")
            )
        )

        title.send_keys(
            "Hero Splendor is the best bike"
        )

        desc = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "gm_review_detail")
            )
        )

        desc.send_keys(
            "Excellent mileage, smooth engine performance and low maintenance cost."
        )