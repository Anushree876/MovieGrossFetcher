from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from tkinter import *
from tkinter import messagebox

import time
import csv
BACKGROUND="#D7D3BF"
FONT=("Trebuchet MS",15,"normal")
release_date_value=None
domestic_gross_value=None
international_gross_value=None
worldwide_gross_value=None

def find_details():
    global release_date_value, domestic_gross_value, international_gross_value, worldwide_gross_value


    title=title_value.get()

    release_date_value.config(text="")
    domestic_gross_value.config(text="")
    international_gross_value.config(text="")
    worldwide_gross_value.config(text="")

    chrome_options=webdriver.ChromeOptions()
    chrome_options.add_experimental_option("detach",True)
    chrome_options.add_argument("--headless")

    driver= webdriver.Chrome(options=chrome_options)
    driver.get("https://www.boxofficemojo.com/")

    search_bar=driver.find_element(By.NAME,value="q")
    search_bar.send_keys(title,Keys.ENTER)


    try:
        link_to_film=driver.find_element(By.LINK_TEXT,value=title)
        link_to_film.click()
        try:
            release_date = driver.find_element(By.XPATH,value='//*[@id="a-page"]/main/div/div[5]/div/div/table[1]/tbody/tr[2]/td[2]').text
        except NoSuchElementException:
            release_date="Not Found"
        finally:
            release_date_label = Label(text="Release Date:", font=("Trebuchet MS",13,"normal"), bg=BACKGROUND)
            release_date_label.grid(row=3, column=1)
            release_date_value.config(text=release_date)

        try:
            domestic_gross = driver.find_element(By.XPATH,value='//*[@id="a-page"]/main/div/div[3]/div[1]/div/div[1]/span[2]/span').text
        except NoSuchElementException:
            domestic_gross="Not Found"
        finally:
            domestic_gross_label = Label(text="Domestic Gross:", font=("Trebuchet MS",13,"normal"), bg=BACKGROUND)
            domestic_gross_label.grid(row=5, column=0)
            domestic_gross_value.config(text=domestic_gross)

        try:
            international_gross = driver.find_element(By.XPATH,value='//*[@id="a-page"]/main/div/div[3]/div[1]/div/div[2]/span[2]/span').text
        except NoSuchElementException:
            international_gross="Not Found"
        finally:
            international_gross_label = Label(text="International Gross:", font=("Trebuchet MS",13,"normal"), bg=BACKGROUND)
            international_gross_label.grid(row=5, column=1)
            international_gross_value.config(text=international_gross)

        try:
            worldwide_gross = driver.find_element(By.XPATH,value='//*[@id="a-page"]/main/div/div[3]/div[1]/div/div[3]/span[2]/span').text
        except NoSuchElementException:
            worldwide_gross="Not Found"
        finally:
            worldwide_gross_label = Label(text="Worldwide Gross:", font=("Trebuchet MS",13,"normal"), bg=BACKGROUND)
            worldwide_gross_label.grid(row=5, column=2)
            worldwide_gross_value.config(text=worldwide_gross)


        print(f"Domestic gross:{domestic_gross}")
        print(f"international gross:{international_gross}")
        print(f"worldwide gross:{worldwide_gross}")

        with open("movie_gross.csv", "a", newline="") as csvfile:
            writer = csv.writer(csvfile, delimiter="|")
            writer.writerow([title, release_date, domestic_gross, worldwide_gross, international_gross])
    except NoSuchElementException:
        messagebox.showinfo(title="Not found ",message="Title Not Found")

    finally:
        loading_label.config(text="")
        window.update()
        time.sleep(2)
        driver.quit()

window=Tk()
window.title("MOVIE OFFICE")
window.geometry("500x500")
window.config(padx=10,pady=10,bg=BACKGROUND)

window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)
window.grid_columnconfigure(3, weight=1)
window.grid_columnconfigure(4, weight=1)

canvas=Canvas(height=150,width=150,bg=BACKGROUND,highlightthickness=0)
logo=PhotoImage(file="movies.png")
canvas.create_image(75,75,image=logo)

canvas.grid(row=0,column=0,columnspan=3,pady=10)
title_label=Label(text="Enter Title:",font=FONT,bg=BACKGROUND)
title_label.grid(row=1,column=0)
title_value=Entry(font=("Trebuchet MS",13,"normal"),width=30)
title_value.grid(row=1,column=1,columnspan=2,pady=10)

search_button=Button(text="Search",font=("Trebuchet MS",13,"normal"),bg=BACKGROUND,command=find_details)
search_button.config(width=10)
search_button.grid(row=2,column=0,columnspan=3,pady=10)


loading_label=Label(text="",font=("Trebuchet MS",17,"normal"),bg=BACKGROUND)
loading_label.grid(row=4,column=1,columnspan=3)

release_date_value=Label(text="",font=("Trebuchet MS",10,"normal"),bg=BACKGROUND)
release_date_value.grid(row=4,column=1)

domestic_gross_value = Label(text="", font=("Trebuchet MS",10,"normal"), bg=BACKGROUND)
domestic_gross_value.grid(row=6, column=0)

international_gross_value = Label(text="", font=("Trebuchet MS", 10, "normal"), bg=BACKGROUND)
international_gross_value.grid(row=6, column=1)

worldwide_gross_value = Label(text="", font=("Trebuchet MS", 10, "normal"), bg=BACKGROUND)
worldwide_gross_value.grid(row=6, column=2)


window.mainloop()

