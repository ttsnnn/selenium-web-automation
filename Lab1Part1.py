# Part №1

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://pastebin.com")

wait = WebDriverWait(driver, 10)
wait.until(EC.presence_of_element_located((By.ID, "postform-text"))).send_keys("An example of lab1.")
driver.find_element(By.XPATH, "//span[@id='select2-postform-expiration-container']").click()
wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(text(),'10 Minutes')]"))).click()
driver.find_element(By.ID, "postform-name").send_keys("Lab1")
driver.find_element(By.XPATH, "//button[@type='submit']").click()

wait.until(lambda d: "pastebin.com/" in d.current_url and len(d.current_url) > 20)
print("Paste created, URL:", driver.current_url)

paste_content = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "textarea"))
).get_attribute("value")

print("Paste text:", paste_content)
assert "An example of lab1." in paste_content