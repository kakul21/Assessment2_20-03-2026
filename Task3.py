from time import sleep
from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
o=ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)

driver.get("https://www.shine.com/registration/")
driver.maximize_window()
driver.find_element(By.ID,"id_file").send_keys(r"C:\Users\hp5cd\OneDrive\Documents\KAKUL JAIN.pdf")
print("Resume file has been uploaded")
driver.close()
