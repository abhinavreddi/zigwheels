
from Pages.zigwheels import HomePage
import time

from Utils.driver_factory import create_driver


def test_best_mileage():

    driver = create_driver()

    try:

        home = HomePage(driver)

        home.open_homepage()

        time.sleep(3)

        home.scroll_to_bikes_section()

        time.sleep(2)

        home.click_best_mileage()

        time.sleep(2)

        bike_names = home.get_bike_names()
        bike_mileages = home.get_bike_mileages()

        print("\n")
        print("=" * 60)
        print("TOTAL BIKES FOUND :", len(bike_names))
        print("=" * 60)

        test_status = True

        for name, mileage in zip(
                bike_names,
                bike_mileages):

            mileage_value = int(
                ''.join(
                    filter(str.isdigit, mileage)
                )
            )

            print(f"{name} --> {mileage}")

            if mileage_value <= 65:
                test_status = False

        print("\n")

        if test_status:
            print("✅ TEST CASE PASSED")
        else:
            print("❌ TEST CASE FAILED")

        assert test_status

    finally:

        driver.quit()