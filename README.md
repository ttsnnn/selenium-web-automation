# Selenium Web Automation

Python laboratory project focused on browser automation and automated web testing using Selenium WebDriver.

The project contains two automated test scenarios that simulate user interactions with web applications and verify their expected behavior.

## Technologies

- Python
- Selenium WebDriver
- Google Chrome
- WebDriverWait
- Expected Conditions (EC)

## Part 1 — Pastebin Automation

Automates the creation of a new paste on [Pastebin](https://pastebin.com).

### Test Scenario

1. Open the Pastebin website.
2. Enter the text `An example of lab1.`
3. Set the paste expiration to **10 Minutes**.
4. Enter `Lab1` as the paste title.
5. Submit the form.
6. Verify that the paste was created and its content matches the input text.
7. Print the paste URL and content to the console.

## Part 2 — Demo Web Shop Testing

Automates product search and cart operations on [Demo Web Shop](http://demowebshop.tricentis.com/).

### Test Scenario

1. Open the Demo Web Shop website.
2. Search for products using the keyword `fiction`.
3. Enable advanced search.
4. Select the **Books** category.
5. Set the price range from **10 to 30**.
6. Execute the search.
7. Open the first product in the search results.
8. Add the product to the shopping cart.
9. Verify that the success notification appears.

## Selenium Features Used

- Browser initialization and navigation with `webdriver.Chrome()`.
- Element location using ID, CSS selectors, and XPath.
- Explicit waits with `WebDriverWait`.
- Expected conditions such as `presence_of_element_located` and `element_to_be_clickable`.
- Form interaction using `send_keys()` and `click()`.
- Result verification using assertions.
- Browser cleanup with `driver.quit()`.

## Project Structure

```text
selenium-web-automation/
├── pastebin_test.py
├── demo_web_shop_test.py
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/ttsnnn/selenium-web-automation.git
cd selenium-web-automation
```

### 2. Install dependencies

```bash
pip install selenium
```

### 3. Run the tests

Run each test separately:

```bash
python pastebin_test.py
python demo_web_shop_test.py
```

Google Chrome must be installed. Selenium Manager can automatically manage the required ChromeDriver version in supported environments.

## Expected Results

- **Pastebin:** A new paste is created with the specified text, title, and expiration time. Its URL and content are printed to the console.
- **Demo Web Shop:** The first product matching the search criteria is added to the shopping cart, and the success notification is verified.

## Academic Context

This project was developed as part of a university laboratory assignment on automated software testing and browser interaction using Selenium WebDriver.
