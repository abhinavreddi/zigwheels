from selenium.webdriver.common.by import By
from Pages.basepage import BasePage

class HomePage(BasePage):

    URL = "https://www.zigwheels.com/"

    # =====================================
    # Common Section
    # =====================================

    NEW_BIKES_SECTION = (
        By.XPATH,
        '//*[@id="newBikes"]/div/div[1]/h2'
    )

    # =====================================
    # Body Type Test
    # =====================================

    SPORTS_TAB = (
        By.XPATH,
        '//*[@id="newBikes2"]/div/div[1]/div/ul/li[1]'
    )

    CRUISER_TAB = (
        By.XPATH,
        '//*[@id="newBikes2"]/div/div[1]/div/ul/li[2]'
    )

    OFFROAD_TAB = (
        By.XPATH,
        '//*[@id="newBikes2"]/div/div[1]/div/ul/li[3]'
    )

    COMMUTER_TAB = (
        By.XPATH,
        '//*[@id="newBikes2"]/div/div[1]/div/ul/li[4]'
    )

    SPORTS_BIKES = (
        By.XPATH,
        "//a[@data-track-label='best-sports-bike']"
    )

    CRUISER_BIKES = (
        By.XPATH,
        "//a[@data-track-label='best-cruiser-bike']"
    )

    OFFROAD_BIKES = (
        By.XPATH,
        "//a[@data-track-label='best-offroad-bike']"
    )

    COMMUTER_BIKES = (
        By.XPATH,
        "//a[@data-track-label='commuter-bike-bike']"
    )

    # =====================================
    # Mileage Test
    # =====================================

    BEST_MILEAGE_TAB = (
        By.XPATH,
        '//*[@id="bike-tabs"]/li[1]'
    )

    BIKE_NAMES = (
        By.XPATH,
        '//*[@id="newBikes"]//a[@data-track-label="best-mileage-bike"]'
    )

    BIKE_MILEAGES = (
        By.XPATH,
        '//*[@id="newBikes"]//a[@data-track-label="best-mileage-bike"]/following-sibling::div[@class="par"]'
    )

    # =====================================
    # Popular Bikes Test
    # =====================================

    POPULAR_TAB = (
        By.XPATH,
        '//*[@id="bike-tabs"]/li[2]'
    )

    POPULAR_BIKES = (
        By.XPATH,
        "//a[@data-track-label='popular-bikes-bike']"
    )

    # =====================================
    # Upcoming Bikes Test
    # =====================================

    UPCOMING_TAB = (
        By.XPATH,
        '//*[@id="bike-tabs"]/li[4]'
    )

    UPCOMING_BIKES = (
        By.XPATH,
        "//a[@data-track-label='upcoming-bikes-bike']"
    )
    SLIDER_NEXT = (
        By.XPATH,
        '//*[@id="zw-cmnSilder"]/div/div/div[2]/span[2]'
    )

    # =====================================
    # Electric Bikes Test
    # =====================================

    ELECTRIC_TAB = (
        By.ID,
        "electric-bikes"
    )

    ELECTRIC_BIKES = (
        By.XPATH,
        "//a[@data-track-label='electric-bike-bike']"
    )
    # =====================================
    # Common Methods
    # =====================================

    def open_homepage(self):
        self.driver.get(self.URL)

    def scroll_to_bikes_section(self):

        section = self.driver.find_element(
            *self.NEW_BIKES_SECTION
        )

        self.scroll_to_element(section)

    # =====================================
    # Mileage Test Methods
    # =====================================

    def click_best_mileage(self):

        self.click(self.BEST_MILEAGE_TAB)

    def get_bike_names(self):
        bikes = self.get_elements(
            self.BIKE_NAMES
        )

        return [
            bike.text.strip()
            for bike in bikes
            if bike.text.strip()
        ]

    def get_bike_mileages(self):
        mileages = self.get_elements(
            self.BIKE_MILEAGES
        )

        return [
            mileage.text.strip()
            for mileage in mileages
            if mileage.text.strip()
        ]

    # =====================================
    # Popular Bike Methods
    # =====================================

    def click_popular_tab(self):
        tab = self.driver.find_element(
            *self.POPULAR_TAB
        )

        self.driver.execute_script(
            "arguments[0].click();",
            tab
        )

    def get_popular_bikes(self):
        bikes = self.driver.find_elements(
            *self.POPULAR_BIKES
        )

        return [
            bike
            for bike in bikes
            if bike.text.strip()
        ]

    # =====================================
    # Upcoming Bike Methods
    # =====================================

    def click_upcoming_tab(self):

        tab = self.driver.find_element(
            *self.UPCOMING_TAB
        )

        self.driver.execute_script(
            "arguments[0].click();",
            tab
        )

    def get_upcoming_bikes(self):

        return self.driver.find_elements(
            *self.UPCOMING_BIKES
        )

    def click_next_slider(self):

        next_btn = self.driver.find_element(
            *self.SLIDER_NEXT
        )

        self.driver.execute_script(
            "arguments[0].click();",
            next_btn
        )

    # =====================================
    # Electric Bike Methods
    # =====================================

    def click_electric_tab(self):

        tab = self.driver.find_element(
            *self.ELECTRIC_TAB
        )

        self.driver.execute_script(
            "arguments[0].click();",
            tab
        )

    def get_electric_bikes(self):

        return self.driver.find_elements(
            *self.ELECTRIC_BIKES
        )

    def click_sports_tab(self):
        self.driver.execute_script(
            "arguments[0].click();",
            self.driver.find_element(*self.SPORTS_TAB)
        )

    def click_cruiser_tab(self):
        self.driver.execute_script(
            "arguments[0].click();",
            self.driver.find_element(*self.CRUISER_TAB)
        )

    def click_offroad_tab(self):
        self.driver.execute_script(
            "arguments[0].click();",
            self.driver.find_element(*self.OFFROAD_TAB)
        )

    def click_commuter_tab(self):
        self.driver.execute_script(
            "arguments[0].click();",
            self.driver.find_element(*self.COMMUTER_TAB)
        )

    def get_sports_bikes(self):
        return self.driver.find_elements(
            *self.SPORTS_BIKES
        )

    def get_cruiser_bikes(self):
        return self.driver.find_elements(
            *self.CRUISER_BIKES
        )

    def get_offroad_bikes(self):
        return self.driver.find_elements(
            *self.OFFROAD_BIKES
        )

    def get_commuter_bikes(self):
        return self.driver.find_elements(
            *self.COMMUTER_BIKES
        )
