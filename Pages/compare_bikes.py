from Utils.driver_setup import driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CompareBikes:

    def __init__(self):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)

    def open_compare(self):
        self.driver.get("https://www.zigwheels.com/bikes/comparison")

    def AddBike1(self, bike_name, variant_name):
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "addCar1"))
        ).click()

        model_box = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "modelSearch-cm")
            )
        )

        model_box.clear()
        model_box.send_keys(bike_name)

        bike = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//li[normalize-space()='{bike_name}']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            bike
        )

        print(f"{bike_name} Selected")

        variant_box = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//input[contains(@placeholder,'Search Variant')]"
                )
            )
        )

        variant_box.clear()
        variant_box.send_keys(variant_name)

        variant = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//div[@id='variantDropDownList-cm']//span[@data-name='{variant_name}']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            variant
        )

        print(f"{variant_name} Variant Selected")

    def AddBike2(self, bike_name, variant_name):
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "addCar2"))
        ).click()

        model_box = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "modelSearch-cm")
            )
        )

        model_box.clear()
        model_box.send_keys(bike_name)

        bike = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//li[normalize-space()='{bike_name}']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            bike
        )

        print(f"{bike_name} Selected")

        variant_box = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//input[contains(@placeholder,'Search Variant')]"
                )
            )
        )

        variant_box.clear()
        variant_box.send_keys(variant_name)

        variant = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//div[@id='variantDropDownList-cm']//span[@data-name='{variant_name}']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            variant
        )

        print(f"{variant_name} Variant Selected")


    def compare_both(self):
        self.driver.find_element(By.XPATH, "//a[@href='javascript:void(0)']").click()

    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[contains(text(),'Please select 2 different variants')]"
                )
            )
        ).text

    def take_screenshot(self, file_name):
        self.driver.save_screenshot(file_name)






    def compare(self):

        self.driver.get("https://www.zigwheels.com/bikes/comparison")

        # Click Add Bike
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "addCar2"))
        ).click()

        # Search Model
        model_box = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "modelSearch-cm")
            )
        )

        model_box.clear()
        model_box.send_keys("TVS Jupiter")

        # Select Honda Activa
        honda_activa = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//li[normalize-space()='TVS Jupiter']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            honda_activa
        )

        print("TVS Jupiter Selected")

        # Wait for Variant Search Box
        variant_box = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//input[contains(@placeholder,'Search Variant')]"
                )
            )
        )

        variant_box.clear()
        variant_box.send_keys("Drum Alloy")

        # Select STD Variant
        std_variant = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//div[@id='variantDropDownList-cm']//span[@data-name='Drum Alloy']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            std_variant
        )

        print("Drum Alloy Variant Selected")

        self.wait.until(
            EC.element_to_be_clickable((By.ID, "addCar1"))
        ).click()

        # Search Model
        model_box = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "modelSearch-cm")
            )
        )

        model_box.clear()
        model_box.send_keys("Honda Activa")

        # Select Honda Activa
        honda_activa = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//li[normalize-space()='Honda Activa']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            honda_activa
        )

        print("Honda Activa Selected")

        # Wait for Variant Search Box
        variant_box = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//input[contains(@placeholder,'Search Variant')]"
                )
            )
        )

        variant_box.clear()
        variant_box.send_keys("STD")

        # Select STD Variant
        std_variant = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//div[@id='variantDropDownList-cm']//span[@data-name='STD']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            std_variant
        )

        print("STD Variant Selected")

        self.driver.find_element(By.XPATH,"//a[@href='javascript:void(0)']").click()

