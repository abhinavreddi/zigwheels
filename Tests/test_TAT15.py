
from Pages.zigwheels import HomePage
from Utils.driver_factory import create_driver
from selenium.webdriver.common.by import By
import time


def validate_category(
        home,
        driver,
        category_name,
        click_tab,
        get_bikes):

    print("\n")
    print("=" * 60)
    print(category_name)
    print("=" * 60)

    click_tab()

    time.sleep(2)

    bikes = get_bikes()

    print(
        "TOTAL BIKES FOUND :",
        len(bikes)
    )

    for i in range(len(bikes)):

        click_tab()

        time.sleep(2)

        bikes = get_bikes()

        card_name = bikes[i].get_attribute(
            "title"
        ).strip()

        print("\n")
        print("CARD NAME :", card_name)

        driver.execute_script(
            "arguments[0].click();",
            bikes[i]
        )

        time.sleep(3)

        page_name = driver.find_element(
            By.XPATH,
            "/html/body/main/div[1]/div/div/div[2]/header/h1"
        ).text.strip()

        print("PAGE NAME :", page_name)

        card_words = set(
            card_name.lower().split()
        )

        page_words = set(
            page_name.lower().split()
        )

        test_status = card_words == page_words

        if test_status:
            print("✅ PASSED")
        else:
            print("❌ FAILED")

        driver.back()

        time.sleep(3)


def test_body_type_bikes():

    driver = create_driver()

    try:

        home = HomePage(driver)

        home.open_homepage()

        time.sleep(3)

        body_type_section = driver.find_element(
            By.XPATH,
            '//*[@id="newBikes2"]'
        )

        home.scroll_to_element(
            body_type_section
        )

        time.sleep(2)

        validate_category(
            home,
            driver,
            "SPORTS BIKES",
            home.click_sports_tab,
            home.get_sports_bikes
        )

        validate_category(
            home,
            driver,
            "CRUISER BIKES",
            home.click_cruiser_tab,
            home.get_cruiser_bikes
        )

        validate_category(
            home,
            driver,
            "OFF ROAD BIKES",
            home.click_offroad_tab,
            home.get_offroad_bikes
        )

        validate_category(
            home,
            driver,
            "COMMUTER BIKES",
            home.click_commuter_tab,
            home.get_commuter_bikes
        )

    finally:

        driver.quit()