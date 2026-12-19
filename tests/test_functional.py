"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")
        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )
        self.browser = webdriver.Chrome(service=service, options=options)
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    # TODO: S1 için ilk test metodunuzu ekleyiniz; sonra akışları genişletiniz.
    # self.browser, self.wait ve self.base_url hazırlıkta tanımlanır.
    def test_s1_initial_page_shows_form_and_guidance(self):
        self.browser.get(self.base_url + "/")

        heading = self.browser.find_element(By.TAG_NAME, "h1")
        self.assertEqual(heading.text, "Öğrenci Sorgulama")
        self.browser.find_element(By.ID, "student-no")
        self.browser.find_element(By.ID, "search-button")
        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci numarası giriniz.")
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])


    
    def search_for(self, student_no):
        """Numara alanına yazar, Ara'ya basar ve yeni sayfanın yüklenmesini bekler."""
        old_page = self.browser.find_element(By.TAG_NAME, "html")
        box = self.browser.find_element(By.ID, "student-no")
        box.clear()
        box.send_keys(student_no)
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(EC.staleness_of(old_page))

    def test_s2_user_searches_and_sees_ada_deniz(self):
        self.browser.get(self.base_url + "/")
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

        self.search_for("20260001")

        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci bulundu.")
        self.browser.find_element(By.ID, "student-result")
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text, "20260001"
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, "Ada Deniz"
        )


    def test_s4_unknown_number_shows_not_found(self):
        self.browser.get(self.base_url + "/")

        self.search_for("99999999")

        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci bulunamadı.")
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

    def test_s7_consecutive_searches_update_result(self):
        self.browser.get(self.base_url + "/")

        self.search_for("20260001")
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, "Ada Deniz"
        )

        self.search_for("20260002")
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, "Ege Kaya"
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text, "20260002"
        )

        self.search_for("99999999")
        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci bulunamadı.")
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

    def test_e1_user_types_number_with_spaces(self):
        self.browser.get(self.base_url + "/")

        self.search_for("  20260002  ")

        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, "Ege Kaya"
        )
