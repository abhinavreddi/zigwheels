from Pages.Create_review import CreateReview

def test_write_review(driver):

    review = CreateReview(driver)

    review.write_review()