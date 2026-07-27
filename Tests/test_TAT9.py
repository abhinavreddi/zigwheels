import time

from Pages.expert_review_page import ExpertReviewsPage
from Pages.home_page import HomePage


def test_bike_expert_reviews(driver):

    try:
        home = HomePage(driver)

        home.open_home_page()

        home.click_expert_reviews()

        reviews_page = ExpertReviewsPage(
            driver
        )

        time.sleep(3)

        reviews_page.click_bike_filter()

        time.sleep(3)

        reviews = reviews_page.get_all_reviews()

        print("\n")
        print("=" * 70)
        print("BIKE EXPERT REVIEWS")
        print("=" * 70)

        for review in reviews:

            print(f"\nTitle     : {review['title']}")
            print(f"Author    : {review['author']}")
            print(f"Date      : {review['date']}")
            print(f"Views     : {review['views']}")
            print(f"Read Time : {review['read_time']}")

            print("-" * 70)

        assert len(reviews) > 0

    except Exception as e:
        print(f"Test Failed: {e}")
        raise

    finally:
        driver.quit()