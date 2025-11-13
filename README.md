# 🧾 Selenium Web Scraping Sample — Municipality Tax Page Automation

This project demonstrates a practical example of **web automation and data extraction** using Selenium.  
It automates navigation through a **municipality e-payment portal**, selects login options, enters credentials, and scrapes dynamically loaded table data for further analysis.

---

## 🚀 Features

- ✅ Automated browser control via **Selenium WebDriver** (Chrome)  
- 🕒 Smart element waiting using **WebDriverWait** and `expected_conditions`  
- 🧩 Dropdown and form interactions with **Select**  
- 🔁 Infinite scroll & dynamic table row extraction  
- 📊 Clean data export to **Excel** using pandas  
- 💡 Reusable scraping logic adaptable to other data-driven websites

---

## 🧠 How It Works

1. Opens the municipality’s **tax debt listing** page  
2. Selects **"Vergi No"** as the login method  
3. Inputs sample tax ID and date (placeholders)  
4. Clicks the **login button** and waits for table data to load  
5. Iteratively scrolls through dynamically loaded rows  
6. Extracts each record’s values and appends them into a pandas DataFrame  
7. Exports the final dataset to an Excel file named `scraped_data.xlsx`

---

## 🧩 Project Structure

    selenium-scraper/
    │
    ├── scraper.py              # Main Selenium script
    ├── scraped_data.xlsx       # Output file (generated automatically)
    └── README.md               # Project documentation

---

## ⚙️ Requirements

- **Python 3.8+** (recommended)  
- **selenium**  
- **webdriver-manager**  
- **pandas**

---

## ▶️ Usage

1. Clone the repository.

2. (Optional) Create a virtual environment and activate it:

    python -m venv venv
    # macOS / Linux
    source venv/bin/activate
    # Windows
    venv\Scripts\activate

4. Update the script (if needed):
   - Replace placeholder input values (tax ID, date) in `scraper.py`.
   - Adjust waiting times or selectors if the target page DOM changes.

5. Run the script:

    python scraper.py

6. Output:
   - The extracted data will be saved to `scraped_data.xlsx` in the project folder.

---

## 🛠 Configuration Tips

- If running in CI or headless environment, enable headless mode in ChromeOptions:
    
        options.add_argument('--headless=new')  # or '--headless' depending on Chrome version

- If you get driver compatibility issues, ensure Chrome version matches `webdriver-manager` download or set an explicit ChromeDriver path.

- For dynamic sites that load rows as you scroll, you can increase sleep/wait times or add more robust checks (e.g., wait until row count stabilizes).

---

## ⚠️ Legal & Ethical Notes

> This script is provided **for educational and testing purposes only**.  
> Ensure you have permission to access or scrape any target website and comply with its **Terms of Service** and **robots.txt** rules.  
> Do not use the script to collect or distribute personal/sensitive data without proper authorization.


