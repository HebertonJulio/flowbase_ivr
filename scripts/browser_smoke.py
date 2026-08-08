"""Smoke test visual e interativo do FlowBase em Chrome.

O servidor precisa estar acessível antes da execução. Por padrão, o script usa
http://127.0.0.1:5000; defina FLOWBASE_BASE_URL para testar outro endereço.
"""

import argparse
import os
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait


MOBILE_ROUTES = (
    "/",
    "/buscar?q=menu",
    "/nice-studio/modulo/desktop-fundamentos",
    "/nice-studio/codigos-prontos",
    "/genesys-composer",
    "/genesys-composer/comparativo-studio",
)


def wait_for_page(driver):
    WebDriverWait(driver, 10).until(
        lambda browser: browser.execute_script("return document.readyState") == "complete"
    )
    driver.execute_async_script(
        "const done = arguments[0]; requestAnimationFrame(() => requestAnimationFrame(done));"
    )


def wait_for_motion(driver):
    driver.execute_async_script("const done = arguments[0]; setTimeout(done, 240);")


def set_viewport(driver, width, height, *, mobile):
    driver.execute_cdp_cmd(
        "Emulation.setDeviceMetricsOverride",
        {
            "width": width,
            "height": height,
            "deviceScaleFactor": 1,
            "mobile": mobile,
        },
    )


def assert_no_horizontal_overflow(driver, route):
    dimensions = driver.execute_script(
        "return {viewport: window.innerWidth, page: document.documentElement.scrollWidth};"
    )
    assert dimensions["page"] <= dimensions["viewport"], (
        f"Overflow horizontal em {route}: "
        f"página={dimensions['page']}px, viewport={dimensions['viewport']}px"
    )


def save_screenshot(driver, directory, name):
    if directory is None:
        return
    directory.mkdir(parents=True, exist_ok=True)
    driver.save_screenshot(str(directory / name))


def run_smoke_test(base_url, screenshots):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-first-run")
    options.add_argument("--window-size=1440,1000")
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})

    driver = webdriver.Chrome(options=options)
    try:
        set_viewport(driver, 1440, 1000, mobile=False)
        driver.get(f"{base_url}/")
        wait_for_page(driver)
        assert driver.title.startswith("NICE CXone Desktop Studio")
        assert driver.find_element(By.ID, "menuButton").get_attribute("aria-expanded") == "true"
        assert driver.find_element(By.ID, "headerSearchInput").is_displayed()
        assert_no_horizontal_overflow(driver, "/ (desktop)")

        theme_toggle = driver.find_element(By.ID, "themeToggle")
        original_theme = driver.execute_script("return document.documentElement.dataset.theme")
        save_screenshot(driver, screenshots, f"desktop-home-{original_theme}.png")
        theme_toggle.click()
        changed_theme = driver.execute_script("return document.documentElement.dataset.theme")
        assert changed_theme != original_theme
        wait_for_motion(driver)
        save_screenshot(driver, screenshots, f"desktop-home-{changed_theme}.png")
        theme_toggle.click()
        wait_for_motion(driver)

        driver.find_element(By.TAG_NAME, "body").send_keys(Keys.CONTROL, "k")
        search_input = driver.switch_to.active_element
        assert search_input.get_attribute("id") == "headerSearchInput"
        search_input.send_keys("audio", Keys.ENTER)
        WebDriverWait(driver, 10).until(lambda browser: "/buscar" in browser.current_url)
        wait_for_page(driver)
        assert len(driver.find_elements(By.CSS_SELECTOR, ".search-result-card")) >= 1
        save_screenshot(driver, screenshots, "desktop-search.png")

        driver.get(f"{base_url}/genesys-composer")
        wait_for_page(driver)
        assert_no_horizontal_overflow(driver, "/genesys-composer (desktop)")
        save_screenshot(driver, screenshots, "desktop-genesys.png")

        set_viewport(driver, 390, 844, mobile=True)
        driver.get(f"{base_url}/")
        wait_for_page(driver)
        assert driver.execute_script("return window.innerWidth") == 390
        menu_button = driver.find_element(By.ID, "menuButton")
        assert menu_button.get_attribute("aria-expanded") == "false"
        assert not driver.find_element(By.CSS_SELECTOR, ".brand-name").is_displayed()
        assert_no_horizontal_overflow(driver, "/ (mobile)")
        save_screenshot(driver, screenshots, "mobile-home.png")

        menu_button.click()
        WebDriverWait(driver, 5).until(
            lambda browser: browser.find_element(By.ID, "menuButton").get_attribute(
                "aria-expanded"
            )
            == "true"
        )
        assert driver.find_element(By.ID, "sidebarOverlay").is_displayed()
        driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
        WebDriverWait(driver, 5).until(
            lambda browser: browser.find_element(By.ID, "menuButton").get_attribute(
                "aria-expanded"
            )
            == "false"
        )

        for route in MOBILE_ROUTES:
            driver.get(f"{base_url}{route}")
            wait_for_page(driver)
            assert_no_horizontal_overflow(driver, route)
            if route == "/genesys-composer":
                save_screenshot(driver, screenshots, "mobile-genesys.png")

        module_url = f"{base_url}/nice-studio/modulo/desktop-fundamentos"
        driver.get(module_url)
        wait_for_page(driver)
        assert driver.find_element(By.CSS_SELECTOR, ".mobile-page-toc").is_displayed()
        favorite_button = driver.find_element(By.ID, "favoriteButton")
        favorite_button.click()
        assert favorite_button.get_attribute("aria-pressed") == "true"
        driver.refresh()
        wait_for_page(driver)
        favorite_button = driver.find_element(By.ID, "favoriteButton")
        assert favorite_button.get_attribute("aria-pressed") == "true"
        favorite_button.click()
        assert favorite_button.get_attribute("aria-pressed") == "false"
        save_screenshot(driver, screenshots, "mobile-module.png")

        driver.find_element(By.TAG_NAME, "body").send_keys("/")
        WebDriverWait(driver, 10).until(lambda browser: "/buscar" in browser.current_url)

        severe_logs = [
            entry
            for entry in driver.get_log("browser")
            if entry.get("level") == "SEVERE"
        ]
        assert not severe_logs, f"Erros no console do navegador: {severe_logs}"
    finally:
        driver.quit()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--base-url",
        default=os.getenv("FLOWBASE_BASE_URL", "http://127.0.0.1:5000").rstrip("/"),
    )
    parser.add_argument(
        "--screenshots",
        type=Path,
        help="Diretório opcional para salvar as capturas de referência.",
    )
    arguments = parser.parse_args()
    run_smoke_test(arguments.base_url, arguments.screenshots)
    print("Smoke test do Chrome concluído: desktop e mobile sem regressões.")


if __name__ == "__main__":
    main()
