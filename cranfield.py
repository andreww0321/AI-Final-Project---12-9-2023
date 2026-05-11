#Name: Andrew White
#Date: 12/9/23
#Description: This program creates an inverted index from Cranfield documents, finds the most relevant documents for queries, and checks how accurate the program's results were

#This imports the libraries necessary for the program
import re
import nltk
import json
import math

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
#@param useStemming - the flag for using stemming
#@param useStopwords - the flag for using stopwords
#@param num - the number of the index
#@param allData - the dictionary storing all the info dumped to the json file
def createIndex(index, maxFrequency, useStemming, useStopwords, num, allData):

    #This opens the cranfield documents and gets their contents
    cranfieldDocs = open("cran.all.1400.txt", "r")
    contents = cranfieldDocs.read()
    cranfieldDocs.close()

    #This uses regular expressions to remove the extra whitespace
    contents = re.sub(r"[\s]+", " ", contents)

    #This uses regular expressions to get all the text from the documents
    text = re.findall(r"\.W(.*?)\.I", contents)

    #This adds the last document's text as the regular expression does not capture it
    text.append("the buckling shear stress of simply-supported infinitely long plates with transverse stiffeners . this report is an extension of previous theoretical investigations of the elastic buckling in shear of flat plates reinforced by transverse stiffeners . the plates are treated as infinitely long and simply-supported along the long sides . stiffeners are spaced at regular intervals, dividing the plate into a number of panels of uniform size . the effect ob bending and torsional stiffnesses of the stiffener upon the buckling shear stress is calculated for the complete range of stiffnesses, for panels with ratios of width to stiffener spacing of graphical forms .")
    
    #This sets up the loop to go through all the documents
    for docNum in range(1400):

        #This calls the preprocess method to normalize the list of words
        words = preprocess(text[docNum], useStemming, useStopwords)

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

    #This opens the json file and gets all the data from it
    index_file = open("cranfield_index.json", "r")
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

#The main method calls all the other methods to run the program
#@param useStemming - the flag for using stemming
#@param useStopwords - the flag for using stopwords
#@param create - the flag of whether or not to create an inverted index
def main(useStemming, useStopwords, create):

    index = {} #The inverted index
    maxFrequency = [] #A list to keep track of the maximum frequency of each document

    if create:
        #This calls the methods to create all the possible inverted indexes and max frequency lists
        allData = {}
        f = open("cranfield_index.json", "w", encoding="utf-8")
        createIndex(index, maxFrequency, False, False, 1, allData)
        createIndex(index, maxFrequency, True, False, 2, allData)
        createIndex(index, maxFrequency, False, True, 3, allData)
        createIndex(index, maxFrequency, True, True, 4, allData)
        
        json.dump(allData, f)
        f.close()
    
    index, maxFrequency = getIndex(useStemming, useStopwords)
    testQueries(index, maxFrequency, useStemming, useStopwords, False)

#The testQueries method takes gets the queries and searches for which document is the most relevant
#@param index - the inverted index
#@param maxFrequency - the list of maximum frequencies for each document
#@param useStemming - the flag for using stemming
#@param useStopwords - the flag for using stopwords
#@param printFlag - the flag for whether to print the results of each individual query to the user
def testQueries(index, maxFrequency, useStemming, useStopwords, printFlag):
    #This opens the cranfield queries and gets their contents
    cranfieldQueries = open("cran.qry.txt", "r")
    contentsQ = cranfieldQueries.read()
    cranfieldQueries.close()

    #This uses regular expressions to remove the extra whitespace
    contentsQ = re.sub(r"[\s]+", " ", contentsQ)

    #This uses regular expressions to get all the text from the documents
    queries = re.findall(r"\.W(.*?)\.I", contentsQ)

    #This adds the last document's query as the regular expression does not capture it
    queries.append("what design factors can be used to control lift-drag ratios at mach numbers above 5 .")

    #These track the occurances of true/false positive/negative overall
    all_tp = 0
    all_tn = 0
    all_fp = 0
    all_fn = 0

    #This gets all the data on which queries are relevant to which documents
    results = open("cranqrel.txt", "r")
    contentsR = results.read()
    results.close()
    contents2 = contentsR.split("\n")
    resultsDict = {}
    
    #This creates a dictionary to store all the results on relevance
    for i in range(225):
        resultsDict[i+1] = {}

    #This stores the data from cranqrel.txt into the results dictionary
    for i in range(len(contents2)):
        temp = contents2[i].split()
        temp[0] = int(temp[0])
        temp[1] = int(temp[1])
        temp[2] = int(temp[2])
        resultsDict[temp[0]][temp[1]] = temp[2]
    
    #This iterates through all the queries
    for q in range(225):

        #This makes an inverted index and max frequency list for the query
        queryList = preprocess(queries[q], useStemming, useStopwords)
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

        #This iterates through all the 1400 documents to see which of them are most relevant for the query
        for i in range(1400):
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
                    idf = math.log(1400)/(len(index[word])+1)+1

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

        #This creates a list of tuples pairing the cosine similarity and the document number
        nums = [i+1 for i in range(1400)]
        tupleTemp = list(zip(weightList, nums))

        #This sorts the list of tuples based on their cosine similarity
        tupleTemp.sort()

        #This makes a new list of just the positions
        newList = []
        for (x,y) in tupleTemp:
            newList.append(y)

        #This makes two lists, one of locations with the highest cosine similarities and one with the lowest ones
        #Note, tupleTop is the same size as how many results were given in cranqrel.txt
        tempNum = len(resultsDict[q+1])
        tupleTop = newList[-tempNum:]
        tupleBottom = newList[:(1400-tempNum)]

        #These track the occurances of true/false positive/negative for individual queries
        tp = 0
        tn = 0
        fp = 0
        fn = 0

        #This calculates the tp, fp, tn, and fn
        for key in range(1400):

            #If marked as relevant
            if key in tupleTop:
                if key in resultsDict[q+1].keys() and (resultsDict[q+1][key]) > 0:
                    tp+=1
                else:
                    fp+=1

            #If marked as not relevant
            else:
                if key not in resultsDict[q+1].keys() or (resultsDict[q+1][key]) == -1:
                    tn +=1
                else:
                    fn += 1
        
        all_tp += tp
        all_tn += tn
        all_fp += fp
        all_fn += fn

        #This prints the results if the flag is true
        if printFlag:
            print(f"Query {q+1} Most Relevant Documents: ")
            for i in range(len(tupleTop)):
                print(tupleTop[i], end=" ")
            print("\n")
            correct = tp + tn
            total = tp + fp + fn + tn
            accuracy = correct/total
            precision = tp / (tp + fp)
            recall = tp / (tp + fn)
            print(f"Accuracy: {accuracy}")
            print(f"Precision: {precision}")
            print(f"Recall: {recall}")
            print("\n")

    #This calculates the accuracy, precision, and recall before displaying them to the user
    correct = all_tp + all_tn
    total = all_tp + all_fp + all_fn + all_tn
    accuracy = correct/total
    precision = all_tp / (all_tp + all_fp)
    recall = all_tp / (all_tp + all_fn)
    print(f"Accuracy: {accuracy}")
    print(f"Precision: {precision}")
    print(f"Recall: {recall}")
        
main(False,False,False)