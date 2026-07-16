from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from Utils.driver_setup import driver


class create_review:

    def __init__(self):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    def write_review(self):

        # ✅ Step 1: Click Review banner
        review_btn = self.wait.until(EC.presence_of_element_located(
            (By.XPATH, "//section[@id='user-reviews']//a")
        ))

        # Scroll + click using JS (prevents intercept issues)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", review_btn)
        self.driver.execute_script("arguments[0].click();", review_btn)

        # ✅ Step 2: Enter bike name
        srch_bar = self.wait.until(EC.element_to_be_clickable(
            (By.ID, "modelSearch")
        ))
        srch_bar.clear()
        srch_bar.send_keys("hero splendor")

        # ✅ Step 3: Wait for dropdown container
        self.wait.until(EC.visibility_of_element_located(
            (By.ID, "modelDropDownList")
        ))

        # ✅ Step 4: Get ALL options
        options = self.wait.until(EC.presence_of_all_elements_located(
            (By.XPATH, "//div[@id='modelDropDownList']//li//a")
        ))

        # ✅ Step 5: Click FIRST option
        self.driver.execute_script("arguments[0].scrollIntoView(true);", options[0])

        try:
            options[0].click()
        except:
            self.driver.execute_script("arguments[0].click();", options[0])

        driven = self.driver.find_element(By.ID,'radio_default')
        if driven.is_selected():
            title  = self.driver.find_element(By.ID,'review_heading').send_keys("hero splendor is the best bike for mileage")
            desc = self.driver.find_element(By.ID,'gm_review_detail').send_keys("Describe about driving experience, mileage, pickup, service cost, engine performance, build quality etc.")
            sbt_btn  = self.driver.find_element(By.ID,'submit_rev').click()

        review =  self.driver.find_element(By.ID,'review_txt')
        print("review written is : ",review.text)



