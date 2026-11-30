# testing testing testing 

# NOT FINISHED :(
#Searching(ROUGH OUTLINE TO GET THE LOGIC AND IDEAS DOWN)
books = [
  {"Title": "Mistborn", "Author": "Brandon Sanderson", "Genre": "Fantasy", "Reading status": "Completed", "My rating": 5}, {"Title": "Hunger Games", "Author": "Suzanne Collins", "Genre": "Dystopian", "Reading status": "Reading", "My rating": 4}, {"Title": "Silent Patient", "Author": "Alex Michaelides", "Genre": "Psychological Thriller", "Reading status": "To Read", "My rating": "Unrated"}, {"Title": "The Hobbit", "Author": "J.R.R. Tolkien", "Genre": "Fantasy", "Reading status": "To Read", "My rating": "Unrated"}
]




#for BOOK  in books: # cycles through each book in the list and temporaley puts it in BOOK
  #  if bookPick in BOOK["Title"].lower() or bookPick in BOOK["Aruthor"].lower(): #checks to see if what the user wrote is inside BOOK
    #    print("Title:", BOOK["Title"])
    #    print("Author:", BOOK["Aruthor"]) 



## Searching Code 
def search_function(books, bookPick):  
    information = []
    #########################################
    for BOOK in books:
        if bookPick.lower() in BOOK["Title"].lower() or bookPick.lower() in BOOK["Author"].lower():
            information.append(BOOK)
    return information
#################################################################
bookPick = input("Search Book").lower() # Gets the users input
Finaloutput = search_function(books, bookPick)


for BOOK in Finaloutput :
    print("Title:", BOOK["Title"])
    print("Author:", BOOK["Author"])

    #Not to SELF MAKE THE HANDLER FOR WHEN NO BOOK IN LIST &


#Filtering Code - Status 

def filtering_Status_funciton(books,Pickfilter):
    Filterinformation = []
    count = 0   # might use later

    if Pickfilter.lower() == "all":
        for FILTER in books:
            Filterinformation.append(FILTER)
            
    else:
        for FILTER in books:
            if Pickfilter.lower() == FILTER["Reading status"].lower():
                Filterinformation.append(FILTER)
            else:
                pass
    return Filterinformation

Pickfilter = "All"   # change to test

Filteroutput = filtering_Status_funciton(books,Pickfilter)
for  FILTER in Filteroutput :
    print("Title:", FILTER["Title"])
    print("Status:", FILTER["Reading status"])
  
#Filtering Code - Rating

def filtering_rating_function(books, ratingFilter):
    Filterinformation = []
    ratingFilter = str(ratingFilter)
    ratingFilter = ratingFilter.lower()

    if ratingFilter == "all":
        for BOOK in books:
            Filterinformation.append(BOOK)
    else:
        for BOOK in books:
            # str() lets us compare 5 with "5", and also handles "Unrated"
            rating = str(BOOK["My rating"])
            rating = rating.lower()
            if ratingFilter == rating:
                Filterinformation.append(BOOK)
    return Filterinformation

ratingFilter = "All"   # placeh holder untill connect with other memembers

RatingOutput = filtering_rating_function(books, ratingFilter)

if len(RatingOutput) == 0:
    print("There's No books with that rating")
else:
    for BOOK in RatingOutput:
        print("Title:", BOOK["Title"])
        print("Rating:", BOOK["My rating"])



#Sorting Code 

#This function helps goes through the dictionary and returns the title so that can be used for the function below
def get_sort_alpha(bookSort):
    return bookSort["Title"]

def get_sort_rating(bookSort):
    rating = bookSort["My rating"]

    if rating == "Unrated":
        return 0
    else:
        return rating

def sorting(books,Order):

    if Order == "A-Z":
        sortedBook = sorted(books, key=get_sort_alpha)
    elif Order == "Z-A":
         sortedBook = sorted(books, key=get_sort_alpha, reverse = True)
    elif Order == "High to Low":
          sortedBook = sorted(books, key=get_sort_rating,       reverse = True)
    elif Order == "Low to High":
              sortedBook = sorted(books, key=get_sort_rating,       )
    else:
        sortedBook = books
    
    return sortedBook
    




