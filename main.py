from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
import time

# Set up Firefox
options = Options()
options.headless = False
options.binary_location = "C:/Users/adam.brooks/AppData/Local/Mozilla Firefox/firefox.exe"

# Launch browser
driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()), options=options)
print("✅ Firefox launched")

# Go to property page
url = "https://qpublic.schneidercorp.com/Application.aspx?AppID=927&LayerID=18058&PageTypeID=4&PageID=8077&Q=1022924893&KeyValue=R0066440"
driver.get(url)
print("🌐 Navigated to:", url)

# Click "I Agree"
try:
    wait = WebDriverWait(driver, 10)
    agree_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Agree')]")))
    agree_button.click()
    print("✅ Clicked 'Agree' button")
    time.sleep(2)
except Exception as e:
    print("⚠️ Could not find or click 'Agree':", e)

# Scrape Owner Name + Mailing Address
try:
    time.sleep(2)

    # Owner + mailing
    owner_name = driver.find_element(By.ID, "ctlBodyPane_ctl01_ctl01_rptOwner_ctl00_lnkOwnerName_lblSearch").text
    address_line1 = driver.find_element(By.ID, "ctlBodyPane_ctl01_ctl01_rptOwner_ctl00_lblAddress").text
    address_line2 = driver.find_element(By.ID, "ctlBodyPane_ctl01_ctl01_rptOwner_ctl00_lblCityStateZip").text
    mailing_address = f"{address_line1.strip()} {address_line2.strip()}"

    print("📬 Owner Name:", owner_name)
    print("🏠 Mailing Address:", mailing_address)

except Exception as e:
    print("⚠️ Could not extract owner/mailing info:", e)

# Situs Address
try:
    situs_address = driver.find_element(By.XPATH, "//td[contains(text(),'Location Address')]/following-sibling::td").text
    print("📍 Situs Address:", situs_address)
except Exception as e:
    print("⚠️ Could not extract Situs Address:", e)



# Done
print("Page title:", driver.title)
input("Press ENTER to close browser...")
driver.quit()
