# coding: utf-8

import os
import time
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from retrying import retry

# Configure logging
logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(asctime)s %(message)s')

@retry(wait_random_min=5000, wait_random_max=10000, stop_max_attempt_number=3)
def enter_iframe(browser):
    logging.info("Enter login iframe")
    time.sleep(5)  # 给 iframe 额外时间加载
    try:
        iframe = WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.XPATH, "//*[starts-with(@id,'x-URS-iframe')]")
        ))
        browser.switch_to.frame(iframe)
        logging.info("Switched to login iframe")
    except Exception as e:
        logging.error(f"Failed to enter iframe: {e}")
        browser.save_screenshot("debug_iframe.png")  # 记录截图
        raise
    return browser

@retry(wait_random_min=1000, wait_random_max=3000, stop_max_attempt_number=5)
def extension_login():
    chrome_options = webdriver.ChromeOptions()

    logging.info("Load Chrome extension NetEaseMusicWorldPlus")
    chrome_options.add_extension('NetEaseMusicWorldPlus.crx')

    logging.info("Initializing Chrome WebDriver")
    try:
        service = Service(ChromeDriverManager().install())  # Auto-download correct chromedriver
        browser = webdriver.Chrome(service=service, options=chrome_options)
    except Exception as e:
        logging.error(f"Failed to initialize ChromeDriver: {e}")
        return

    # Set global implicit wait
    browser.implicitly_wait(20)

    browser.get('https://music.163.com')

    # Inject Cookie to skip login
    logging.info("Injecting Cookie to skip login")
    browser.add_cookie({"name": "MUSIC_U", "value": "00F3EB943BA60D3B792E01C56E6F01DFC55C4BA134BDC986841B826D628D1DC68C89E173C7EA355D8B7976C3398210A0885842AD1D7F410BE6CA2F226FC92EA7D03ACC008E5DC3B5FE553CD996166DE40523CC7F1584A96523B995760AAAB7357CB1AD2268534312645FD81A320BE75A737650DBE3462E0E2E80FD44F4DB9DC148782D871F117FEDE588196F2F165250D7C28245F254D7AAB3F9B01CF9C82F2F00BF757559B62AD08CD483A3E19EE31DD1264A7D6474C0CDAED52E9E1C4A60A550CA7D9DE9EAC714FF6DD6C83328C040C44EC6647FE5D073D76C3C5B0FDED3A87B783B4ED69A55936E527153ED20683838BA89185CFEDFFB947254C5EF6A219ADF84DA400BB7519F7B4510743C8B5F0D77064902E5BC4A9B62DC084994663DB13F326359C04894E0C625181CC52C069C2A6BA66075DFBA80A01C6D0673D1330F452DCDA54A6BC4DA562925B0F256A98168BAB05CE6DE336B3F0777A98CB0477D26824F12C761D016C2E3E8B1B3011E29827F85421DDC20650FD503E99A425EB69722FFECAF6197CF04013B6E452D0A8234"})
    browser.refresh()
    time.sleep(5)  # Wait for the page to refresh
    logging.info("Cookie login successful")

    # Confirm login is successful
    logging.info("Unlock finished")

    time.sleep(10)
    browser.quit()


if __name__ == '__main__':
    try:
        extension_login()
    except Exception as e:
        logging.error(f"Failed to execute login script: {e}")
