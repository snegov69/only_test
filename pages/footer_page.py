from selenium.webdriver.common.by import By
from .base_page import BasePage

class FooterPage(BasePage):

    FOOTER_BLOCK = (By.CSS_SELECTOR, "body > main > footer > div.Footer_grid__lfZ34")

    # Пример элементов внутри футера (можно расширить)
    FOOTER_LINKS = [
        (By.CSS_SELECTOR, "body > main > footer > div.Footer_grid__lfZ34 > p.text2.Footer_text___ATim"),
        (By.CSS_SELECTOR, "body > main > footer > div.Footer_grid__lfZ34 > div.ContactsLinks_contactLinks__vex86.Footer_contacts__s7c9v"),
        (By.CSS_SELECTOR, "body > main > footer > div.Footer_grid__lfZ34 > div.Telegram_telegramWrap__USZkq.Footer_telegram__Y0DSn"),
        (By.CSS_SELECTOR, "body > main > footer > div.Footer_grid__lfZ34 > div.Documents_documentsWrap__iNfwU.Footer_documents___mRvU")
    ]

    def open(self):
        self.driver.get("https://only.digital/")

    def footer_is_visible(self):
        footer = self.wait_for(self.FOOTER_BLOCK)
        return footer.is_displayed()

    def elements_exist(self):
        footer = self.wait_for(self.FOOTER_BLOCK)
        results = {}
        for by, selector in self.FOOTER_LINKS:
            elements = footer.find_elements(by, selector)
            results[f"{by}: {selector}"] = len(elements) > 0
        return results
