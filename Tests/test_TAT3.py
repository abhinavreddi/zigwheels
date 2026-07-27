
from Pages.home_page import HomePage


def test_city_filter(driver):

    hp = HomePage(driver)

    hp.city_filter("Chennai")