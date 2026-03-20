from time import sleep
from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
o=ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)

driver.get("https://www.prokabaddi.com/")
driver.maximize_window()
driver.find_element(By.XPATH,"//a[@title='Standings']").click()
Matches_Played = driver.find_element(By.XPATH,"(//div//div[@class='table-data matches-play'])[9]").text
print("Matches Played:",Matches_Played)
Matches_Won = driver.find_element(By.XPATH,'(//div//div[@class="table-data matches-won"])[9]').text
print("Matches Won:",Matches_Won)
Matches_lost = driver.find_element(By.XPATH,'(//div//div[@class="table-data matches-lost"])[9]').text
print("Matches Lost:",Matches_lost)
Score_diff = driver.find_element(By.XPATH,'(//div//div[@class="table-data score-diff"])[9]').text
print("Score Diff:",Score_diff)
Points = driver.find_element(By.XPATH,'(//div//div[@class="table-data points"])[9]').text
print("Points:",Points)
driver.close()

