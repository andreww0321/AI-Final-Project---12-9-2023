#Name: Andrew White
#Date: 12/9/23
#Description: This program creates a web crawler to get the contents of muhlenberg.edu

#This imports the libraries necessary for the program
import requests
import time
import re
import urllib3

#The main method calls all the other methods and starts the crawling process
def main():

    #The startLinks control where the crawling begins
    startLink = "https://www.muhlenberg.edu"
    startLink2 = "https://www1.lehigh.edu"

    #This checks the robots.txt page and gets the links of all the pages that cannot be crawled on
    #Note: I used Lehigh's website for this section because Muhlenberg does not have an extensive robots.txt
    robotsLink = startLink2 + "/robots.txt"
    robots = requests.get(robotsLink)
    robotsText = robots.text
    limits = re.findall(r"Disallow\: ([\S]+)", robotsText)
    for i in range(len(limits)):
        limits[i] = startLink2 + limits[i]

    #This creates the stack of absolute links that lead back to Muhlenberg
    stack = [startLink]

    #This creates the visited list to keep track of the links that have already been visited
    visited = []

    #This keeps track of the number of links for the entire program
    totalAbsNum = 0
    totalRelNum = 0

    #This is the number of times the program crawls
    crawlNum = 10000

    #This sets up the loop to crawl 10000 pages of the Muhlenberg site
    for numFile in range(crawlNum):
        #The flag and while loop makes it so the program keeps popping values from the stack until it finds one that exists and has not been visited yet
        flag = True
        while flag:
            currentLink = stack.pop()
            if currentLink not in visited:
                visited.append(currentLink)
                #The try and except catches any links that cause errors to occur
                try:
                    r = requests.get(currentLink)

                    #Crawl delay says how many nanoseconds to wait
                    time.sleep(1)

                    #Checks for if page does not exist (404 error)
                    if r.status_code == 200:
                        contents = r.text
                        flag = False
                except (requests.exceptions.RequestException, requests.exceptions.TooManyRedirects, urllib3.exceptions.LocationParseError) as e:
                    continue
        
        print(f"File {numFile+1}: {currentLink}")

        #This goes through the contents, finds all the links, and stores them in a list
        allLinks = []
        findLinks = re.findall(r"href\=[\"\']([\S]+)[\"\']", contents)
        allLinks+= findLinks
        findLinks = re.findall(r"src\=[\"\']([\S]+)[\"\']", contents)
        allLinks+= findLinks
        findLinks = re.findall(r"srcset\=[\"\']([\S]+)[\"\']", contents)
        allLinks+= findLinks

        #This goes through the list to find how many links are absolute and how many are relative
        absLinks = []
        nonAbsLinks = []
        for i in range(len(allLinks)):
            if allLinks[i].startswith("http"):
                if "muhlenberg.edu" in allLinks[i]:
                    absLinks.append(allLinks[i])
            else:
                #This turns the relative link into an absolute link
                nonAbsLinks.append(startLink + allLinks[i])
        absNum = len(absLinks)
        relNum = len(nonAbsLinks)
        allAbsLinks = absLinks + nonAbsLinks
        totalAbsNum += absNum
        totalRelNum += relNum

        #This opens a text file to store the contents and number of links
        f = open("crawler_contents" + str(numFile+1) + ".txt", "w", encoding="utf-8")
        f.write(f"Current Link: {currentLink}\n")
        f.write(f"Number of Absolute Links: {absNum}\n")
        f.write(f"Number of Relative Links: {relNum}\n")
        f.write(contents)
        f.close()

        #This calls the linksFilter method to get the links that lead to Muhlenberg and add them to the stack
        linksFilter(allAbsLinks, limits, stack)

    print(f"The crawling has finished, and it found {crawlNum} pages")
    print(f"Number of Absolute Links: {totalAbsNum}")
    print(f"Number of Relative Links: {totalRelNum}")
    print(f"Number of All Links: {totalAbsNum + totalRelNum}")

#The linksFilter method goes through all the links and finds the ones that lead to another site on Muhlenberg to add them to the stack
#@param allAbsLinks - the list of all the absolute links
#@param limits - the list of websites not to travel to (from robots.txt)
#@param stack - the stack of all the links
def linksFilter(allAbsLinks, limits, stack):
    for i in range(len(allAbsLinks)):
        #This checks to make sure the limnk is not an image or one of the websites listed on robots.txt
        if (allAbsLinks[i] not in limits) and (".jpg" not in allAbsLinks[i]) and (".pdf" not in allAbsLinks[i]) and (".png" not in allAbsLinks[i]) and ("siteassets" not in allAbsLinks[i]) and (".css" not in allAbsLinks[i]) and (".webp" not in allAbsLinks[i]) and ("media/prospectiveweb" not in allAbsLinks[i]) and ("media/contentassets" not in allAbsLinks[i]) and (".js" not in allAbsLinks[i]) and ("cdn-cgi" not in allAbsLinks[i]) and ("#" not in allAbsLinks[i]) and ("edumailto" not in allAbsLinks[i]) and ("wp-content" not in allAbsLinks[i]):
            stack.append(allAbsLinks[i])

main()