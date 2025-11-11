import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")

    # Включаем сбор логов браузера
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.delete_all_cookies()
    yield driver

    # После теста можно вывести логи браузера (ошибки)
    logs = driver.get_log('browser')
    if logs:
        print("\n=== Browser console errors/warnings ===")
        for entry in logs:
            if entry['level'] in ['SEVERE', 'WARNING', 'ERROR']:
                print(f"[{entry['level']}] {entry['message']}")

    driver.quit()
