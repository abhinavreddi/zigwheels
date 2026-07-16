from Pages.HomePage import homepage
from Pages.compare_bikes import CompareBikes

from Pages.compare_bikes import CompareBikes


def test_same_bike_error():
    obj = CompareBikes()

    obj.open_compare()

    obj.AddBike1(
        "Honda Activa",
        "STD"
    )

    obj.AddBike2(
        "Honda Activa",
        "STD"
    )

    obj.compare_both()

    error_msg = obj.get_error_message()

    if "Please select 2 different variants" in error_msg:
        obj.take_screenshot(
            "Screenshots/same_bike_error.png"
        )



def test_compare_different_bikes():
    obj = CompareBikes()

    obj.open_compare()

    obj.AddBike1(
        "Honda Activa",
        "STD"
    )

    obj.AddBike2(
        "TVS Jupiter",
        "Drum Alloy"
    )

    obj.compare_both()
