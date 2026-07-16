from Pages.HomePage import homepage


def test_city_filter():
    hp = homepage()
    hp.city_filter("Chennai")