
from Pages.home_page import HomePage

def test_upcoming_bikes(driver):
    hp = HomePage(driver)

    hp.check_upcoming_bikes()
    hp.display_upcoming_bikes()