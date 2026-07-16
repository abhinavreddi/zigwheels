import time

from selenium.webdriver import Keys
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support import wait
from selenium.webdriver.support.wait import WebDriverWait

from Utils.driver_setup import driver


class homepage:
    def __init__(self):
        self.driver = driver

    def check_upcoming_bikes(self):
        self.driver.find_element(By.XPATH, "//span[contains(text(),'NEW BIKES')]").click()
        self.driver.find_element(By.XPATH, "//a[@title='Upcoming Bikes']").click()
        assert self.driver.current_url == "https://www.zigwheels.com/upcoming-bikes"

    def display_upcoming_bikes(self):

        bikes = self.driver.find_elements(
            By.XPATH,
            "//ul[@id='modelList']/li[contains(@class,'modelItem')]"
        )

        print("\nUpcoming Bikes (Price < ₹4 Lakhs)\n")
        count = 0
        for bike in bikes:
            try:
                price = bike.get_attribute("data-price")

                # Skip records with no price
                if not price:
                    continue

                price = int(price)

                if price < 400000:

                    bike_name = bike.find_element(
                        By.XPATH, ".//strong"
                    ).text.strip()

                    bike_price = bike.find_element(
                        By.XPATH, ".//*[contains(@class,'b fnt-15')]"
                    ).text.strip()

                    launch_date = bike.find_element(
                        By.XPATH, ".//*[contains(text(),'Expected')]"
                    ).text.strip()

                    # Skip empty records
                    if bike_name:
                        count += 1
                        print(f"Bike Name : {bike_name}")
                        print(f"Price     : {bike_price}")
                        print(f"Launch    : {launch_date}")
                        print("-" * 40)

            except:
                continue
        print(count)

    def search_bikes(self,search):
        search_bar = self.driver.find_element(By.ID,"headerSearch")
        search_bar.send_keys(search)
        time.sleep(5)
        search_bar.submit()
        time.sleep(5)
        assert self.driver.current_url == "https://www.zigwheels.com/honda-bikes/"

    def city_filter(self,location):
        wait = WebDriverWait(self.driver, 10)

        # Step 1: enter city
        city_bar = wait.until(EC.element_to_be_clickable(
            (By.NAME, "usedCarCity")
        ))
        city_bar.clear()
        city_bar.send_keys(location)

        # Step 2: wait until dropdown visible
        city_option = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//ul[contains(@class,'ui-autocomplete')]//a[text()='{location}']")
            )
        )

        # Step 3: scroll to element
        self.driver.execute_script("arguments[0].scrollIntoView(true);", city_option)

        # Step 4: try normal click, fallback to JS
        try:
            city_option.click()
        except:
            self.driver.execute_script("arguments[0].click();", city_option)




        heading = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//div[contains(text(),'High Demand Used Cars in Chennai')]")
            )
        )

        cars = heading.find_elements(
            By.XPATH,
            "./following-sibling::div//a[contains(@class,'fnt-22')]"
        )

        print("\nHigh Demand Used Cars in Chennai\n")

        for car in cars:
            print(car.text.strip())


    def extract_upcoming_bikes(self):
        bikes = self.driver.find_elements(By.CSS_SELECTOR, ".bike-card")

        print("Found bikes:", len(bikes))
        bike_details = []
        for bike in bikes:
            try:
                name = bike.find_element(By.CSS_SELECTOR, ".bike-name").text
                price = bike.find_element(By.CSS_SELECTOR, ".bike-price").text
                launch_date = bike.find_element(By.CSS_SELECTOR, ".launch-date").text
                bike_details.append({
                    "name": name,
                    "price": price,
                    "launch_date": launch_date
                })
            except Exception as e:
                print("Error:", e)
        return bike_details
