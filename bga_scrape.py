from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import undetected_chromedriver as uc
from time import sleep
import math
import pandas as pd

def starter(d):
    storyDatabase = pd.DataFrame()
    outputData = pd.DataFrame()
    try: 
        for page in range(76,121): 
            page+=1
            print(page)
            d.get(f"https://illinoisanswers.org/category/investigations/page/{page}")
            modalTry(d)
            newbatch = storyClicker(d)
            storyDatabase = pd.concat([storyDatabase, newbatch], ignore_index=True)
        storyDatabase.to_csv('output.csv', index=False)
    except: 
        storyDatabase.to_csv('output.csv', index=False)

def storyClicker(d):
    tempDatabase = pd.DataFrame()
    links = d.find_elements(by=By.CSS_SELECTOR, value="div > header > h2 > a")
    for i in range(len(links)):
        modalTry(d)
        links = d.find_elements(by=By.CSS_SELECTOR, value="div > header > h2 > a")
        #print(links[i])
        print(i)  
        title = links[i].text
        print(title)
        byline = d.find_elements(by=By.CSS_SELECTOR, value="div > div.entry-meta > span.byline")[i].text
        date = d.find_elements(by=By.CSS_SELECTOR, value="div > div.entry-meta > span.posted-on")[i].text
        try:
            links[i].click()
        except:
            title, byline, date, storyCopy, dictString = "ERR", "ERR", "ERR", "ERR", "ERR"
        try: 
            storyCopy, linkDict = pageScraper(d)
        except: 
            storyCopy, dictString = "ERR", "ERR"
        d.back()
        if linkDict == "ERR": 
            dictString  = "ERR"
        else: 
            dictString = str([f"{key}: {val}" for key, val in linkDict.items()])
        storyData = pd.DataFrame({
            "title": [title],
            "byline": [byline],
            "date": [date],
            "storyCopy": [storyCopy.replace('\n', ' ')],
            "linkDict": [dictString]
        })
        #print("STORYDATA")
        #print(storyData)
        tempDatabase = pd.concat([tempDatabase, storyData], ignore_index=True)                                                                                          
    return tempDatabase

def pageScraper(d):
    tempLinkDict = {}
    try: 
        content = d.find_element(by=By.CSS_SELECTOR, value="div.entry-content").text
        linkArray = d.find_elements(by=By.CSS_SELECTOR, value="div.entry-content > p > a")
        for j in range(len(linkArray)):
            linkText = d.find_elements(by=By.CSS_SELECTOR, value="div.entry-content > p > a")[j].text
            #print(linkText)
            linkLink = d.find_elements(by=By.CSS_SELECTOR, value="div.entry-content > p > a")[j].get_attribute("href")
            tempLinkDict.update({linkText : linkLink})
            #print(tempLinkDict)
    except: 
        content = "ERR"
        tempLinkDict = "ERR"
    return content, tempLinkDict

def modalTry(d):
    try: 
        d.find_element(by=By.CSS_SELECTOR, value="div.newspack-popup-wrapper > div > button").click()
    except: 
        pass

def main():
    op = webdriver.ChromeOptions()
    op.add_experimental_option("prefs", {
    "download.default_directory": "/home/droo/py/bga_scrape/dl",
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "plugins.always_open_pdf_externally": True,
    "safebrowsing.enabled": True
    })
    #op.add_argument("--headless=new")
    driver = webdriver.Chrome(options=op)
    driver.implicitly_wait(.5)
    try:
        starter(driver)
    finally:
        driver.quit()
    driver.quit()

if __name__=="__main__": 
    main()