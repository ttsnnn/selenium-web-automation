# Part №2

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    print("Start")

    driver.get("http://demowebshop.tricentis.com/")

    search_text = "fiction"
    search_box = wait.until(EC.presence_of_element_located((By.ID, "small-searchterms")))
    search_box.send_keys(search_text)
    print(f"Search completed: {search_text}")

    driver.find_element(By.CSS_SELECTOR, "input.button-1.search-box-button").click()

    adv_search_checkbox = wait.until(EC.element_to_be_clickable((By.ID, "As")))
    adv_search_checkbox.click()
    print("Advanced search activated.")

    category = "Books"
    category_dropdown = wait.until(EC.presence_of_element_located((By.ID, "Cid")))
    for option in category_dropdown.find_elements(By.TAG_NAME, "option"):
        if option.text.strip() == category:
            option.click()
            break
    print(f"Selected category: {category}")

    price_from, price_to = "10", "30"
    driver.find_element(By.ID, "Pf").send_keys(price_from)
    driver.find_element(By.ID, "Pt").send_keys(price_to)
    print(f"The price range is set: {price_from} - {price_to}")

    driver.find_element(By.CSS_SELECTOR, "input.button-1.search-button").click()

    first_item = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".product-item .details a"))
    )
    product_name = first_item.text
    first_item.click()
    print(f"First product selected: {product_name}")

    add_to_cart_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Add to cart']"))
    )
    add_to_cart_button.click()

    success_message = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".bar-notification.success"))
    ).text

    assert "The product has been added to your shopping cart" in success_message, "Товар не додано!"
    print(f"{success_message}")

    print("Test successfully completed")

finally:
    driver.quit()
