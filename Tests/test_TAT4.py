from Pages.Create_review import create_review

def test_write_review():
    review = create_review()
    review.write_review()