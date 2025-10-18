from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from webdriver_manager.firefox import GeckoDriverManager
import time

# Set up Firefox
options = Options()
options.headless = False
options.binary_location = "C:/Users/adam.brooks/AppData/Local/Mozilla Firefox/firefox.exe"

# Launch browser
driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()), options=options)
print("✅ Firefox launched")

# Navigate to a test page
url = "https://example.com"
driver.get(url)
print("🌐 Opened:", driver.title)

# Pause to view result
time.sleep(3)
driver.quit()
print("✅ Browser closed")
