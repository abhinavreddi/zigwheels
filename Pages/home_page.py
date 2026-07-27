from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:

    # NEWS & REVIEWS
    NEWS_REVIEWS = (
        By.XPATH,
        "//*[@id='headerNewVNavWrap']/nav/ul/li[1]"
    )

    EXPERT_REVIEWS = (
        By.XPATH,
        "//*[@id='headerNewVNavWrap']/nav/ul/li[1]/ul/li[2]/a"
    )

    # NEW BIKES
    NEW_BIKES = (
        By.XPATH,
        "//*[@id='headerNewVNavWrap']/nav/ul/li[3]/span"
    )

    UPCOMING_BIKES = (
        By.XPATH,
        "//*[@id='headerNewVNavWrap']/nav/ul/li[3]/ul/li[4]/a"
    )

    BIKE_DEALERS = (
        By.XPATH,
        "//*[@id='headerNewVNavWrap']/nav/ul/li[3]/ul/li[7]/a"
    )

    def __init__(self, driver):
        self.driver = driver

    def open_home_page(self):

        self.driver.get(
            "https://www.zigwheels.com/"
        )

    def click_expert_reviews(self):

        actions = ActionChains(
            self.driver
        )

        news_reviews = WebDriverWait(
            self.driver,
            15
        ).until(
            EC.visibility_of_element_located(
                self.NEWS_REVIEWS
            )
        )

        actions.move_to_element(
            news_reviews
        ).perform()

        expert_reviews = WebDriverWait(
            self.driver,
            15
        ).until(
            EC.element_to_be_clickable(
                self.EXPERT_REVIEWS
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            expert_reviews
        )

    def click_upcoming_bikes(self):

        actions = ActionChains(
            self.driver
        )

        new_bikes = WebDriverWait(
            self.driver,
            15
        ).until(
            EC.visibility_of_element_located(
                self.NEW_BIKES
            )
        )

        actions.move_to_element(
            new_bikes
        ).perform()

        upcoming = WebDriverWait(
            self.driver,
            15
        ).until(
            EC.element_to_be_clickable(
                self.UPCOMING_BIKES
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            upcoming
        )

    def click_bike_dealers(self):

        actions = ActionChains(
            self.driver
        )

        new_bikes = WebDriverWait(
            self.driver,
            15
        ).until(
            EC.visibility_of_element_located(
                self.NEW_BIKES
            )
        )

        actions.move_to_element(
            new_bikes
        ).perform()

        bike_dealers = WebDriverWait(
            self.driver,
            15
        ).until(
            EC.element_to_be_clickable(
                self.BIKE_DEALERS
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            bike_dealers
        )

    def check_upcoming_bikes(self):

        # Hover on NEW BIKES menu
        new_bikes_menu = WebDriverWait(
            self.driver, 10
        ).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//span[contains(text(),'NEW BIKES')]")
            )
        )

        ActionChains(self.driver).move_to_element(
            new_bikes_menu
        ).perform()

        # Click Upcoming Bikes from dropdown
        upcoming_bikes = WebDriverWait(
            self.driver, 10
        ).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[@title='Upcoming Bikes']")
            )
        )

        upcoming_bikes.click()

        WebDriverWait(
            self.driver, 10
        ).until(
            EC.url_contains("/upcoming-bikes")
        )

        assert self.driver.current_url == \
               "https://www.zigwheels.com/upcoming-bikes"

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

    def search_bikes(self, search):
        search_bar = self.driver.find_element(By.ID, "headerSearch")
        search_bar.send_keys(search)
        time.sleep(5)
        search_bar.submit()
        time.sleep(5)
        assert self.driver.current_url == "https://www.zigwheels.com/honda-bikes/"

    def city_filter(self, location):

        wait = WebDriverWait(self.driver, 20)

        # Enter city
        city_bar = wait.until(
            EC.element_to_be_clickable(
                (By.NAME, "usedCarCity")
            )
        )

        city_bar.clear()
        city_bar.send_keys(location)

        # Select city from autocomplete
        city_option = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//ul[contains(@class,'ui-autocomplete')]//*[contains(text(),'{location}')]"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            city_option
        )

        # Wait for page update
        wait.until(
            lambda d: location.lower() in d.page_source.lower()
        )

        # Print page title for debugging
        print("\nCurrent URL:", self.driver.current_url)
        print("Page Title:", self.driver.title)

        # Get all used-car cards
        cars = self.driver.find_elements(
            By.XPATH,
            "//a[contains(@class,'fnt-22')]"
        )

        print(f"\nUsed Cars in {location}\n")

        for car in cars:

            text = car.text.strip()

            if text:
                print(text)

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