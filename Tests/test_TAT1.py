from Pages.HomePage import homepage

def test_upcoming_bikes():
    hp = homepage()
    hp.check_upcoming_bikes()
    hp.display_upcoming_bikes()
