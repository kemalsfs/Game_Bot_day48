from selenium import webdriver
from selenium.webdriver.common.by import By
import time


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://ozh.github.io/cookieclicker/")

time.sleep(3)
language = driver.find_element(By.ID, "langSelect-EN")
language.click()

time.sleep(3)
cookie = driver.find_element(By.ID, "bigCookie")


def buy():
    available_products = driver.find_elements(By.CSS_SELECTOR, "#products .product.unlocked.enabled")
    if len(available_products) > 0:
        available_products[-1].click()


def upgrade():
    available_upgrades = driver.find_elements(By.CSS_SELECTOR, "#upgrades div")
    for upgrade in available_upgrades:
        try:
            upgrade.click()
        except:
            pass


start_time = time.time()
last_check_time = time.time()
while True:
    cookie.click()

    if time.time()-last_check_time >= 10:
        buy()
        upgrade()
        last_check_time = time.time()

    if time.time()-start_time >= 20:
        driver.close()
        break
