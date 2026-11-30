import time

from selenium import webdriver
from selenium.webdriver.common.by import By



driver.implicitly_wait(4)

driver.maximize_window()

driver.get("https://www.saucedemo.com/")

driver.find_element(By.ID, "user-name").send_keys("standard_user")

driver.find_element(By.CSS_SELECTOR, "#password").send_keys("secret_sauce")

driver.find_element(By.XPATH,"//input[@type='submit']").click()

products = driver.find_elements(By.XPATH,"//div[@class='inventory_list']/div")

actualProductNames = ["Sauce Labs Backpack", "Sauce Labs Bike Light","Sauce Labs Bolt T-Shirt"]

browserProductName = []

for product in products:
    name = product.find_element(By.XPATH, "div[2]/div/a/div").text

    if name in actualProductNames:
        browserProductName.append(name)
        product.find_element(By.XPATH, "div[2]/div/button").click()

driver.find_element(By.CSS_SELECTOR,".shopping_cart_link").click()

productsInsideCard = driver.find_elements(By.XPATH,"//div/div[@class='cart_item']")

for product in productsInsideCard:

    if actualProductNames[1] == product.find_element(By.XPATH,"div/a/div").text:

        product.find_element(By.XPATH,"div/div/button").click()

driver.find_element(By.ID, "checkout").click()

driver.find_element(By.NAME,"firstName").send_keys("Ilham")
driver.find_element(By.ID,"last-name").send_keys("Aliyev")
driver.find_element(By.CSS_SELECTOR,"#postal-code").send_keys("80-645")

driver.find_element(By.ID, "continue").click()

summary = 0
products = driver.find_elements(By.XPATH,"//div[@class='cart_item']")
for product in products:
    actualPrice = product.find_element(By.XPATH, "div/div[2]/div").text
    actual_price_number = float(actualPrice.split("$")[1])
    summary = summary + actual_price_number

browserPrice = driver.find_element(By.CSS_SELECTOR, "[data-test='subtotal-label']").text

browser_price_number = float(browserPrice.split("$")[1])

assert summary == browser_price_number

driver.find_element(By.ID,"finish").click()


completeOrderMessage = driver.find_element(By.CSS_SELECTOR,".complete-header").text

assert "Thank you" in completeOrderMessage



time.sleep(3)


