from selenium import webdriver


driver = webdriver.Chrome()
driver.get("https://www.zigwheels.com/")
driver.implicitly_wait(10)
driver.maximize_window()


