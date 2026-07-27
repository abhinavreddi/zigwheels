from datetime import datetime

from Pages.compare_bikes import CompareBikes


from datetime import datetime
from Pages.compare_bikes import CompareBikes


def test_same_bike_error(driver):

    obj = CompareBikes(driver)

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

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    obj.take_screenshot(
        f"Screenshots/same_bike_error_{timestamp}.png"
    )

    print(
        obj.get_error_message()
    )

def test_compare_different_bikes(driver):

    obj = CompareBikes(driver)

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

    print(
        "Comparison Successful"
    )