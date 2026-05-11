#Name: Andrew White
#Date: 12/9/23
#Description: This program creates a GUI for the user to enter a query and find the most relevant document

#This gets the necessary imports
from tkinter import *
from inverted_index import *
import webbrowser
 
#This creates the window for the GUI
root=Tk()

bestDoc = ["https://www.muhlenberg.edu/" for i in range(10)] #The placeholder links before the user submits a query
userInput=StringVar() #The user's inputted query
stemming = "Turn Stemming On" #The label for the stemming button
stopwords = "Turn Stopwords On" #The label for the stopwords button
stemmingFlag = False #The flag controlling stemming
stopwordsFlag = False #The flag controlling stopwords

#The callMethod happens when the user hits the button, and it calls the main method from the inverted_index file to calculate the cosine similarities
def callMethod():
    global stemmingFlag
    global stopwordsFlag
    send = userInput.get()

    #This calls the method with True and False values based on the flags
    if stemmingFlag and stopwordsFlag:
        bestDoc = main(send, True, True, False)
    elif stemmingFlag and not stopwordsFlag:
        bestDoc = main(send, True, False, False)
    elif not stemmingFlag and stopwordsFlag:
        bestDoc = main(send, False, True, False)
    else:
        bestDoc = main(send, False, False, False)

    #This updates the most relevant document in the GUI and binds the link to the text
    answer1.config(text = bestDoc[0])
    answer1.bind("<Button-1>", lambda e: goToLink(bestDoc[0]))
    answer2.config(text = bestDoc[1])
    answer2.bind("<Button-1>", lambda e: goToLink(bestDoc[1]))
    answer3.config(text = bestDoc[2])
    answer3.bind("<Button-1>", lambda e: goToLink(bestDoc[2]))
    answer4.config(text = bestDoc[3])
    answer4.bind("<Button-1>", lambda e: goToLink(bestDoc[3]))
    answer5.config(text = bestDoc[4])
    answer5.bind("<Button-1>", lambda e: goToLink(bestDoc[4]))
    answer6.config(text = bestDoc[5])
    answer6.bind("<Button-1>", lambda e: goToLink(bestDoc[5]))
    answer7.config(text = bestDoc[6])
    answer7.bind("<Button-1>", lambda e: goToLink(bestDoc[6]))
    answer8.config(text = bestDoc[7])
    answer8.bind("<Button-1>", lambda e: goToLink(bestDoc[7]))
    answer9.config(text = bestDoc[8])
    answer9.bind("<Button-1>", lambda e: goToLink(bestDoc[8]))
    answer10.config(text = bestDoc[9])
    answer10.bind("<Button-1>", lambda e: goToLink(bestDoc[9]))

#The goToLink method adds a link to the text
#@param link - the link it adds onto the text
def goToLink(link):
    webbrowser.open(link)

#The stemmingChange method changes the label on the stemming button and the value of the stemming flag
def stemmingChange():
    global stemmingFlag
    if not stemmingFlag:
        stemmingButton.config(text="Turn Stemming Off")
        stemmingFlag = True
    else:
        stemmingButton.config(text="Turn Stemming On")
        stemmingFlag = False

#The stopwordsChange method changes the label on the stopwords button and the value of the stopwords flag
def stopwordsChange():
    global stopwordsFlag
    if not stopwordsFlag:
        stopwordsButton.config(text="Turn Stopwords Off")
        stopwordsFlag = True
    else:
        stopwordsButton.config(text="Turn Stopwords On")
        stopwordsFlag = False

root.geometry("1200x800") #The size of the GUI
label = Label(root, text = "Please enter a query below") #The instructions for the user
query = Entry(root, textvariable = userInput, width = 50) #The text box for the user to enter the query
answer = Label(root, text = "The ten most relevant documents are the following:", fg="red") 
answer1 = Label(root, text = bestDoc[0]) #Result 1
answer2 = Label(root, text = bestDoc[1]) #Result 2
answer3 = Label(root, text = bestDoc[2]) #Result 3
answer4 = Label(root, text = bestDoc[3]) #Result 4
answer5 = Label(root, text = bestDoc[4]) #Result 5
answer6 = Label(root, text = bestDoc[5]) #Result 6
answer7 = Label(root, text = bestDoc[6]) #Result 7
answer8 = Label(root, text = bestDoc[7]) #Result 8
answer9 = Label(root, text = bestDoc[8]) #Result 9
answer10 = Label(root, text = bestDoc[9]) #Result 10
submit = Button(root, text = "Submit", command=callMethod) #The button to calculate the most relevant document
label2 = Label(root, text = "Options:") #The section to control stemming and stopwords filtering
stemmingButton = Button(root, text = "Turn Stemming On", command=stemmingChange) #The button to control the stemming flag
stopwordsButton = Button(root, text = "Turn Stopwords On", command=stopwordsChange) #The button to control the stopwords flag

#This adds all the labels, entries, and buttons to the window
label.pack(expand=True)
query.pack(expand=True)
answer.pack(expand=True)
answer1.pack(expand=True)
answer2.pack(expand=True)
answer3.pack(expand=True)
answer4.pack(expand=True)
answer5.pack(expand=True)
answer6.pack(expand=True)
answer7.pack(expand=True)
answer8.pack(expand=True)
answer9.pack(expand=True)
answer10.pack(expand=True)
submit.pack(expand=True)
label2.pack(expand=True)
stemmingButton.pack(expand=True)
stopwordsButton.pack(expand=True)

root.mainloop()  
