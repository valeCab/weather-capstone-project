import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def get_browser_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    # custom user-agent to avoid simple scraping blocks
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    driver = webdriver.Chrome(options=options)
    return driver

def scrape_weather_data(urls):
    driver = get_browser_driver()
    scraped_records = []

    # scraped URLs to avoid duplication
    visited_urls = set()

    for url in urls:
        if url in visited_urls:
            continue
        visited_urls.add(url)
        
        try:
            driver.get(url)
            # wait for weather element container
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "weather-card"))
            )
            
            cards = driver.find_elements(By.CLASS_NAME, "weather-card")
            for card in cards:
                # missing tags gracefully with try/except
                try:
                    city = card.find_element(By.CLASS_NAME, "city-name").text
                except Exception:
                    city = None

                try:
                    temp = card.find_element(By.CLASS_NAME, "temperature").text
                except Exception:
                    temp = None

                try:
                    condition = card.find_element(By.CLASS_NAME, "condition").text
                except Exception:
                    condition = None

                scraped_records.append({
                    "city": city,
                    "temperature_raw": temp,
                    "condition": condition,
                    "source_url": url
                })

        except Exception as e:
            print(f"Error scraping {url}: {e}")

    driver.quit()
    return pd.DataFrame(scraped_records)

if __name__ == "__main__":
    # URL list
    target_urls = [
        "https://www.timeanddate.com/weather/japan/tokyo",
        "https://www.timeanddate.com/weather/spain/madrid"
    ]
    df_raw = scrape_weather_data(target_urls)
    df_raw.to_csv("data/raw_weather_data.csv", index=False)
    print(f"Scraped {len(df_raw)} raw records.")