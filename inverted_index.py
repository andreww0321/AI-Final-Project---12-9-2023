#Name: Andrew White
#Date: 12/9/23
#Description: This program creates an inverted index from the contents of muhlenberg.edu

#This imports the libraries necessary for the program
import re
import nltk
import math
import json

#These are the specific imports used for stopwords
nltk.download("wordnet")
nltk.download("omw-1.4")
nltk.download('stopwords')
from nltk.corpus import stopwords
stopwords = set(stopwords.words('english'))

#These imports allow for stemming
from nltk.stem import PorterStemmer
nltk.download("punkt")
ps = PorterStemmer()

#The createIndex method creates the inverted index
#@param index - the inverted index
#@param maxFrequency - the list of maximum frequencies for each document
#@param search - the number of documents
#@param useStemming - the flag for using stemming
#@param useStopwords - the flag for using stopwords
#@param num - the number of the inverted index
#@param allData - the dictionary storing all the info dumped to the json file
def createIndex(index, maxFrequency, search, useStemming, useStopwords, num, allData):
    #This sets up the loop to go through all the documents
    for docNum in range(search):
        
        #This gets the document, opens it, and reads the first three lines to avoid adding them to the contents
        document = "clean_contents" + str(docNum+1)+".txt"
        file = open(document, "r", encoding="utf8")

        #This stores the file's contents
        contents = file.read()

        #This calls the preprocess method to normalize the list of words
        words = preprocess(contents, useStemming, useStopwords)

        maxNum = 1 #The number of times the most common word appears
        
        #This adds each word to the inverted index
        for i in words:
            if i not in index:
                index[i] = {(docNum+1):1}
            elif (docNum+1) not in index[i]:
                index[i][(docNum+1)] = 1
            else:
                index[i][(docNum+1)]+=1
                #This updates the maxNum variable if it finds another word has a higher frequency
                if index[i][(docNum+1)] > maxNum:
                    maxNum = index[i][(docNum+1)]

        #This adds the maximum frequency to the list
        maxFrequency.append(maxNum)

    #This writes the index and max frequency list to a file
    allData["invertedIndex" + str(num)] = index
    allData["maxFrequency" + str(num)] = maxFrequency

#The preprocess method takes a String and gets a list of words from it by sorting through it
#@param contents - the contents read from the file
#@param useStemming - the flag for using stemming
#@param useStopwords - the flag for using stopwords
#@return words3 - the list of words that have been filtered and normalized
def preprocess(contents, useStemming, useStopwords):

    #This turns all the words to lowercase
    contents = contents.lower()

    #This removes punctuation
    contents = re.sub(r'[^\w\s]', '', contents)

    #This puts all the words into a list
    words = contents.split()

    #This uses stemming if specified in the method's useStemming flag
    words2 = []
    if useStemming:
        for i in range(len(words)):
            words2.append(ps.stem(words[i]))
    else: 
        words2 = words
    
    #This uses stopwords filtering if specified in the method's useStopwords flag
    words3 = []
    if useStopwords:
        for i in range(len(words2)):
            temp = words2[i]
            if temp not in stopwords:
                words3.append(temp)
    else:
        words3 = words2
    return words3

#The getIndex method gets the data from a json file
#@param useStemming - the flag for using stemming
#@param useStopwords - the flag for using stopwords
#@return - the inverted index and max frequency list from the json file
def getIndex(useStemming, useStopwords):
    index_file = open("crawler_index.json", "r")
    allData = json.load(index_file)
    if not useStemming and not useStopwords:
        temp = allData["invertedIndex1"]
        temp2 = allData["maxFrequency1"]
    elif useStemming and not useStopwords:
        temp = allData["invertedIndex2"]
        temp2 = allData["maxFrequency2"]
    elif not useStemming and useStopwords:
        temp = allData["invertedIndex3"]
        temp2 = allData["maxFrequency3"]
    else:
        temp = allData["invertedIndex4"]
        temp2 = allData["maxFrequency4"]
    #The json file turns ints into Strings, so this turns them back to ints
    for word in temp.keys():
        temp[word] = {int(k):(v) for k,v in temp[word].items()}

    return temp, temp2

#The main method calls all the other methods
#@param queryInput - the query inputted by the user
#@param useStemming - the flag for using stemming
#@param useStopwords - the flag for using stopwords
#@param create - the flag of whether the program should create an index or get one stored to a file
#@return - a list of the most relevant documents
def main(queryInput, useStemming, useStopwords, create):
    index = {} #The inverted index
    maxFrequency = [] #A list to keep track of the maximum frequency of each document
    search = 6281 #Number of documents

    if create:
        #This calls the methods to create all the possible inverted indexes and max frequency lists
        allData = {}
        f = open("crawler_index.json", "w", encoding="utf-8")
        createIndex(index, maxFrequency, search, False, False, 1, allData)
        createIndex(index, maxFrequency, search, True, False, 2, allData)
        createIndex(index, maxFrequency, search, False, True, 3, allData)
        createIndex(index, maxFrequency, search, True, True, 4, allData)
        
        json.dump(allData, f)
        f.close()
    
    index, maxFrequency = getIndex(useStemming, useStopwords)

    query = queryInput #The user's query

    #This preprocccesses the query and then makes a dictionary of all the words in the dictionary
    queryList = preprocess(query, useStemming, useStopwords)
    queryDict = {} #The dictionary of words in the query
    maxQuery = 1 #Keeps track of the maximum frequency in the query
    for word in queryList:
        if word not in queryDict:
            queryDict[word] = 1
        else:
            queryDict[word] += 1
            if queryDict[word] > maxQuery:
                maxQuery == queryDict[word]

    #This creates a list of all the words in the query
    queryList = list(queryDict.keys())

    #This calculates all the cosine similarities of the documents
    weightList = [] #The list of all the final calculations

    #This iterates through all the documents
    for i in range(search):
        totalWeight = 0 #The tf.idf
        magnitude_q = 0 #The magnitude of the query
        magnitude_doc = 0 #The magnitude of the document

        #This iterates through all the words in the query
        for word in queryList:
            #This makes sure the word appears in the inverted index
            if word in index:

                #tf of query
                tf_q = queryDict[word]/maxQuery

                #idf of query and document
                #The first +1 is to prevent zero in demoninator if word appears in no documents, the last +1 is to prevent getting 0 if taking log of 1
                idf = math.log(search)/(len(index[word])+1)+1

                #tf of doc
                #This makes sure the word appears in the specified document
                if (i+1) in list(index[word].keys()):
                    tf_doc = index[word][(i+1)]/maxFrequency[i]
                else:
                    tf_doc = 0
                
                #magnitude of query
                magnitude_q+= (tf_q*idf)*(tf_q*idf)

                #magnitude of doc
                magnitude_doc+= (tf_doc*idf)*(tf_doc*idf)

                #The tf.idf
                totalWeight += tf_q*idf*tf_doc*idf
        
        #This adds the cosine similarity calculation to the list
        if magnitude_doc==0:
            weightList.append(0)
        else:
            weightList.append(totalWeight/math.sqrt(magnitude_q)*math.sqrt(magnitude_doc))

    #This gets the maximum cosine similarity and finds the link that goes with it
    bestLinkList = []
    for i in range(10):
        bestDoc = weightList.index(max(weightList))
        weightList[bestDoc] = 0 #This changes the max cosine similarity to 0 to prevent it from being repeated
        bestOpen = open("crawler_contents" + str(bestDoc+1) + ".txt", "r", encoding="utf8")
        bestLink = bestOpen.readline()
        bestLink = re.sub(r"Current Link\: ", "", bestLink)
        bestLinkList.append(bestLink)
        bestOpen.close()

    #This returns the most relevant document to the user
    return bestLinkList

#This calls the main method and displays the results to the user
answer = main("physics is a difficult science for studying", True, False, False)
print(f"\nThe ten most relevant documents are the following:\n")
for i in range(10):
    print(answer[i]+"\n")
    