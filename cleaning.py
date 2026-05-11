#Name: Andrew White
#Date: 12/9/23
#Description: This program cleans all the crawled folders to get rid of the html tages

#This imports BeautifulSoup to help with the cleaning process
from bs4 import BeautifulSoup

#This iterates through all the documents
for i in range(6281):

    #This opens the documents and gets all the contents besides the first three lines
    document = "crawler_contents" + str(i+1)+".txt"
    file = open(document, "r", encoding="utf8")
    for j in range(3):
        file.readline()

    #This stores the file's contents and makes them lowercase
    contents = file.read().lower()

    #This finds all the contents that are not a part of the html tags
    soup = BeautifulSoup(contents, 'lxml')
    text = soup.get_text(separator='\n', strip=True)

    #This writes the cleaned contents to a new file
    f = open("clean_contents" + str(i+1) + ".txt", "w", encoding="utf-8")
    f.write(text)
    f.close()

