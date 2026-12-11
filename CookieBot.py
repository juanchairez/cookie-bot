import time
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By


def main():
    browser = None

    try:
        chrome_config = webdriver.ChromeOptions()
        chrome_config.add_experimental_option("detach", True)

        browser = webdriver.Chrome(chrome_config)
        browser.get("http://orteil.dashnet.org/experiments/cookie/")

        cookie_button = browser.find_element(By.CSS_SELECTOR, "#cookie")
        store_elements = browser.find_elements(By.CSS_SELECTOR, "#store div")
        if not store_elements:
            print("No se encontraron mejoras en la tienda.")
            return

        store_elements.pop()
        elements_ids = [element.get_attribute("id") for element in store_elements]
        start_bot_time = time.time()

        while time.time() - start_bot_time < 60 * 5:
            round_time = time.time()
            while time.time() - round_time < 5:
                cookie_button.click()

            current_money = int(
                browser.find_element(By.ID, "money").text.replace(",", "")
            )
            store_prices = [
                price.text.split("-")
                for price in browser.find_elements(By.CSS_SELECTOR, "#store b")
            ]
            if store_prices:
                store_prices.pop()
            if len(store_prices) < len(elements_ids):
                print("No se pudieron leer todos los precios de la tienda.")
                continue

            for offer_index in range(len(elements_ids) - 1, -1, -1):
                try:
                    cost = int(
                        store_prices[offer_index][1].strip().replace(",", "")
                    )
                except (IndexError, ValueError) as error:
                    print(f"No se pudo leer el precio de una mejora: {error}")
                    continue

                if cost < current_money:
                    browser.find_element(By.ID, elements_ids[offer_index]).click()
                    break

        print(browser.find_element(By.ID, "cps").text)
    except WebDriverException as error:
        print(f"Error de Selenium: {error}")
        if browser is not None:
            try:
                browser.quit()
            except WebDriverException as cleanup_error:
                print(f"No se pudo cerrar Chrome correctamente: {cleanup_error}")


if __name__ == "__main__":
    main()



