
from Pages.zigwheels import HomePage
from Utils.driver_factory import create_driver
from selenium.webdriver.common.by import By
import time


def test_electric_bikes():

    driver = create_driver()

    try:

        home = HomePage(driver)

        home.open_homepage()

        time.sleep(3)

        home.scroll_to_bikes_section()

        time.sleep(2)

        home.click_electric_tab()

        time.sleep(2)

        bikes = home.get_electric_bikes()

        print("\n")
        print("=" * 60)
        print("TOTAL ELECTRIC BIKES :", len(bikes))
        print("=" * 60)

        for i in range(len(bikes)):

            home.click_electric_tab()

            time.sleep(2)

            bikes = home.get_electric_bikes()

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

            battery_capacity = driver.find_element(
                By.XPATH,
                '//*[@id="seoContSpecs"]/div[1]/table/tbody/tr[3]/td[1]'
            ).text

            charging_time = driver.find_element(
                By.XPATH,
                '//*[@id="seoContSpecs"]/div[1]/table/tbody/tr[4]/td[1]'
            ).text

            print(
                "Battery Capacity Field :",
                battery_capacity
            )

            print(
                "Charging Time Field :",
                charging_time
            )

            test_status = (
                    "Battery Capacity" in battery_capacity
                    or
                    "Charging Time" in charging_time
            )

            if test_status:
                print(
                    "✅ ELECTRIC BIKE VERIFIED"
                )
            else:
                print(
                    "❌ NOT AN ELECTRIC BIKE"
                )

            assert test_status

            driver.back()

            time.sleep(3)

    finally:

        driver.quit()