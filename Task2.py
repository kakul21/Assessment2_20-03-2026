from time import sleep
from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
o=ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)

driver.get("https://www.saucedemo.com/")
driver.maximize_window()
wait = WebDriverWait(driver, 10)
Username = driver.find_element(By.ID,"user-name").send_keys("visual_user")
print("Username is:",Username)
driver.find_element(By.ID,"password").send_keys("secret_sauce")
driver.find_element(By.ID,"login-button").click()
wait = WebDriverWait(driver, 10)
title = driver.find_element(By.CLASS_NAME,"title").text
print("Page Title:",title)
list_of_items = driver.find_elements(By.CLASS_NAME,"inventory_item_name")
print("\nItems are:")
for items in list_of_items:
    print(items.text)
price_items = driver.find_elements(By.CLASS_NAME,"inventory_item_price")
print("\nPrices of Items are:")
for items in price_items:
    print(items.text)
driver.implicitly_wait(10)
print("Fourth Product has been added to cart")
driver.find_element(By.XPATH,'(//div//button[@class="btn btn_primary btn_small btn_inventory "])[4]').click()
driver.close()