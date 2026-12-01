# testing testing testing 

# NOT FINISHED :(
#Searching(ROUGH OUTLINE TO GET THE LOGIC AND IDEAS DOWN)

## Searching Code 
def search_function(books, bookPick):  
    information = []
    #########################################
    for BOOK in books:
        if bookPick.lower() in BOOK["title"].lower() or bookPick.lower() in BOOK["author"].lower():
            information.append(BOOK)
    return information
#################################################################

#Filtering Code - Status 

def filtering_Status_funciton(books,Pickfilter):
    Filterinformation = []

    if Pickfilter.lower() == "all statuses":
        for FILTER in books:
            Filterinformation.append(FILTER)
            
    else:
        for FILTER in books:
            if Pickfilter.lower() == FILTER["status"].lower():
                Filterinformation.append(FILTER)
    return Filterinformation
  
#Filtering Code - Rating

def filtering_rating_function(books, ratingFilter):
    Filterinformation = []
    ratingFilter = ratingFilter.lower()

    if ratingFilter == "all ratings":
        for BOOK in books:
            Filterinformation.append(BOOK)

    elif ratingFilter == "unrated":
        for BOOK in books:
            if BOOK["rating"] == "Unrated":
                Filterinformation.append(BOOK)

    else:
        ratingNumber = int(ratingFilter)
        for BOOK in books:
            if BOOK["rating"] != "Unrated":
                if int(BOOK["rating"]) == ratingNumber:
                    Filterinformation.append(BOOK)
    return Filterinformation

#Sorting Code 

def get_sort_alpha(bookSort):
    return bookSort["title"].lower()

def author_key(bookSort):
    return bookSort["author"].lower()

def statusSort(bookSort):
    return bookSort["status"].lower()

def SortRating(bookSort):
    rating = bookSort["rating"]

    if rating == "Unrated":
        return 0
    else:
        return float(rating)

def online_rating_num(bookSort):
    rating = bookSort["online_rating"]
    if rating == "Unrated":
        return 0
    if rating == "":
        return 0
    if rating == None:
        return 0

    return float(rating)

def sorting(books, field, descending):
    if field == "title":
        if descending == True:
            sortedBook = sorted(books, key=get_sort_alpha, reverse=True)
        else:
            sortedBook = sorted(books, key=get_sort_alpha)

#################################################################
    elif field == "author":
        if descending == True:
            sortedBook = sorted(books, key=author_key, reverse=True)
        else:
            sortedBook = sorted(books, key=author_key)

################################################################# 
    elif field == "status":
        if descending == True:
            sortedBook = sorted(books, key=statusSort, reverse=True)
        else:
            sortedBook = sorted(books, key=statusSort)


#################################################################

    elif field == "online_rating":
        if descending == True:
            sortedBook = sorted(books, key=online_rating_num, reverse=True)
        else:
            sortedBook = sorted(books, key=online_rating_num)

#################################################################
    elif field == "rating":
        if descending == True:
            sortedBook = sorted(books, key=SortRating, reverse=True)
        else:
            sortedBook = sorted(books, key=SortRating)
    else:
        sortedBook = books
    
    return sortedBook