from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd

# Setup Chrome options
options = webdriver.ChromeOptions()
# options.add_argument('--headless')  # Run in headless mode for faster execution
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--start-maximized')  # Start maximized

# Initialize the Chrome driver
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)

# Open the target URL
driver.get('https://ebelediye.uskudar.bel.tr/vezne/borc/list')

# Wait until the 'Giriş Yöntemi' dropdown is present and select 'Vergi No'
wait = WebDriverWait(driver, 10)
girisyontem_dropdown = wait.until(EC.presence_of_element_located((By.ID, "girisyontem")))
select = Select(girisyontem_dropdown)
select.select_by_visible_text('Vergi No')

# Input the tax number
vergi_input = driver.find_element(By.NAME, "vergi")
vergi_input.send_keys("01010101")

# Input the date
date_input = driver.find_element(By.XPATH, "//input[@class='dx-texteditor-input']")
date_input.send_keys("01-01-0101")

# Click the "Giriş" button
giris_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Giriş')]")
giris_button.click()

# Wait for the table to load
wait.until(EC.presence_of_element_located((By.CLASS_NAME, "dx-data-row")))


# Function to scroll to a specific row
def scroll_to_row(driver, row_element):
    driver.execute_script("arguments[0].scrollIntoView();", row_element)


# Extract data
data = []
extracted_row_indices = set()

# Initial wait to ensure the table is fully loaded
time.sleep(5)

# Scroll and extract data until all rows are processed
while True:
    rows = driver.find_elements(By.CSS_SELECTOR, 'tr.dx-data-row')
    if not rows:
        break

    for row in rows:
        row_index = row.get_attribute("aria-rowindex")
        if row_index and row_index not in extracted_row_indices:
            scroll_to_row(driver, row)
            time.sleep(1)  # Wait for the row to be scrolled into view
            cols = row.find_elements(By.TAG_NAME, 'td')
            row_data = [col.text for col in cols[2:]]  # Skip the first two columns
            data.append(row_data)
            print(row_data)  # Print the row data
            extracted_row_indices.add(row_index)

    # Check if there are new rows loaded to process
    new_rows = driver.find_elements(By.CSS_SELECTOR, 'tr.dx-data-row')
    new_row_indices = {row.get_attribute("aria-rowindex") for row in new_rows}
    if new_row_indices <= extracted_row_indices:
        break

# Convert to DataFrame
headers = ['Kapı No', 'Daire No', 'Borç Servisi', 'Açıklama', 'Yıl', 'Dönem', 'Son Ö. Tarihi', 'Tutar', 'Gecikme',
           'Toplam']
df = pd.DataFrame(data, columns=headers)

# Save to Excel
df.to_excel('scraped_data.xlsx', index=False, sheet_name='Sheet1')

# Close the WebDriver
driver.quit()

print("Data scraped and saved to scraped_data.xlsx")
