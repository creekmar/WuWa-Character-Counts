"""
Author: Ming Creekmore
This is a program that scrapes data from a WuWa site in order to count the number of words in each character's kits
"""

import requests
from bs4 import BeautifulSoup
import string
import matplotlib.pyplot as plt

char_word_counts = {}

def find_char_word_counts():
    base = "https://wuthering.gg"
    URL = base + "/characters/"
    page = requests.get(URL)
    soup = BeautifulSoup(page.content, "html.parser")
    for lst in soup.find_all("ul", class_="list"):
        # for each character, get their webpage and scrape their kit descriptions
        for child in lst.find_all("li"):
            char_name = child.a["href"].split("/")[-1]
            child_page = requests.get(base + child.a["href"])
            child_soup = BeautifulSoup(child_page.content, "html.parser")
            child_soup = child_soup.find("div", class_="abilities")

            # looking apecifically for character skills
            desc = ""
            for skill in child_soup.find_all("div", class_="ability"):
                # get rid of skill dmg details
                tag = skill.find("div", class_ = "skill-details")
                if tag:
                    tag.decompose()
                desc += skill.get_text(separator=" ", strip=True)
                
            # removing any unfiltered {}
            loc = desc.find("{")
            while loc != -1:
                loc2 = desc.find("}", loc)
                desc = desc[:loc] + desc[loc2+1:]
                loc = desc.find("{", loc)
            
            # count words 
            word_list = desc.split(" ")
            word_count = 0
            file = open("words.txt", "w", encoding="utf-8")
            for word in word_list:
                word = word.strip()
                if word not in string.punctuation and word != "" and word != "\n":
                    word_count += 1
                    file.write(word + "\n")
            file.close()
                    
            char_word_counts[char_name] = word_count
                    
def save_results():
    sorted_list = sorted(char_word_counts.items(), key=lambda item: item[1])
    names = [item[0] for item in sorted_list]
    values = [item[1] for item in sorted_list]
    
    f = open("Wuwa_char_word_counts.txt", "w", encoding="utf-8")
    sorted_dict = dict(sorted_list)
    for key in sorted_dict:
        f.write(f"{key}: {sorted_dict[key]}\n")
    f.close()

    plt.figure(figsize=(10, 5))
    plt.bar(names, values)
    plt.xlabel("Character")
    plt.ylabel("Word Count")
    plt.title("Word Count in Character Kits")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig("Wuwa_char_word_counts.png")
    plt.show()

        
if __name__ == "__main__":
    find_char_word_counts()
    save_results() 
    print("saved results to Wuwa_char_word_counts.txt and Wuwa_char_word_counts.png") 
