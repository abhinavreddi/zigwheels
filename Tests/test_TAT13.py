
from Pages.zigwheels import HomePage
from Utils.driver_factory import create_driver
from selenium.webdriver.common.by import By
import time


def test_popular_bikes():

    driver = create_driver()

    try:

        home = HomePage(driver)

        home.open_homepage()

        time.sleep(3)

        home.scroll_to_bikes_section()

        time.sleep(2)

        home.click_popular_tab()

        time.sleep(2)

        bikes = home.get_popular_bikes()

        print("\n")
        print("=" * 60)
        print("TOTAL POPULAR BIKES :", len(bikes))
        print("=" * 60)

        total_bikes = len(bikes)

        for i in range(total_bikes):

            home.scroll_to_bikes_section()

            time.sleep(2)

            home.click_popular_tab()

            time.sleep(2)

            bikes = home.get_popular_bikes()

            bike_name = bikes[i].text.strip()

            if not bike_name:
                continue

            print("\n")
            print("=" * 50)
            print("BIKE :", bike_name)

            driver.execute_script(
                "arguments[0].click();",
                bikes[i]
            )

            time.sleep(3)

            rating = driver.find_element(
                By.XPATH,
                "/html/body/main/div[1]/div/div/div[2]/div[2]/span[1]/span/span"
            ).text

            reviews = driver.find_element(
                By.XPATH,
                "/html/body/main/div[1]/div/div/div[2]/div[2]/span[2]"
            ).text

            rating_value = float(
                rating.split("/")[0]
            )

            review_count = int(
                ''.join(
                    filter(str.isdigit, reviews)
                )
            )

            print("Rating :", rating_value)
            print("Reviews :", review_count)

            if rating_value > 4 or review_count > 2000:
                print("✅ PASSED")
            else:
                print("❌ FAILED")

            driver.back()

            time.sleep(3)

    finally:

        driver.quit()