
from Pages.zigwheels import HomePage
from Utils.driver_factory import create_driver
from selenium.webdriver.common.by import By
import time


def test_upcoming_bikes():

    driver = create_driver()

    try:
        home = HomePage(driver)
        home.open_homepage()
        time.sleep(3)
        home.scroll_to_bikes_section()

        time.sleep(2)

        home.click_upcoming_tab()

        time.sleep(2)

        bikes = home.get_upcoming_bikes()

        print("\n")
        print("=" * 60)
        print("VISIBLE UPCOMING BIKES :", len(bikes))
        print("=" * 60)

        for i in range(len(bikes)):

            home.click_upcoming_tab()

            time.sleep(2)

            bikes = home.get_upcoming_bikes()

            bike_name = bikes[i].get_attribute(
                "title"
            ).strip()

            print("\n")
            print("=" * 50)
            print("BIKE :", bike_name)

            driver.execute_script(
                "arguments[0].click();",
                bikes[i]
            )

            time.sleep(3)

            launch_date = driver.find_element(
                By.XPATH,
                "/html/body/main/div[1]/div/div/div[2]/div[3]/div[1]/ul/li[2]/span[2]/span[1]"
            ).text

            expected_launch = driver.find_element(
                By.XPATH,
                "/html/body/main/div[1]/div/div/div[2]/div[3]/div[1]/ul/li[2]/span[2]/span[3]"
            ).text

            print("Launch Date :", launch_date)
            print("Launch Text :", expected_launch)

            test_status = (
                launch_date.strip() != ""
                and
                "Expected" in expected_launch
            )

            if test_status:
                print("✅ PASSED")
            else:
                print("❌ FAILED")

            driver.back()

            time.sleep(3)

    finally:

        driver.quit()