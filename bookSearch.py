## Nayal's Section




#books = [{"title": "Test", "author": "Me", "status": "Reading", "rating": 5}]





## Searching Code 

# loops through the books and grabs any where the search is in the title or author
# gives back a new list of just those

## https://www.youtube.com/watch?v=W8KRzm-HUcc
# https://www.w3schools.com/python/ref_string_lower.asp
# https://www.w3schools.com/python/ref_list_append.asp



def search_function(books, bookPick): 
    information = []
    # lower() on both sides so capital letters dont change the result
    for BOOK in books:
        if bookPick.lower() in BOOK["title"].lower() or bookPick.lower() in BOOK["author"].lower():
            information.append(BOOK)
    return information
#################################################################






#Filtering Code - Status 

# only keeps books with the same status as the dropdown
# the gui sends "all statuses" if nothing is picked, so in that case just keep everything
def filtering_Status_funciton(books,Pickfilter):

    Filterinformation = []

    if Pickfilter.lower() == "all statuses": # if the dropdown says all statuses, skip the checking and keep everything
        for FILTER in books:
            Filterinformation.append(FILTER) 
            
    else:
        for FILTER in books:
            if Pickfilter.lower() == FILTER["status"].lower():
                Filterinformation.append(FILTER)
                #print(Filterinformation)
                
    return Filterinformation
  
#Filtering Code - Rating

# same idea as the status one but for rating
# "all ratings" keeps every book
# str() turns the stored rating into text, so for example  "4" can match with 4 or "5" with 5
# lower() makes sure capital letters dont affect the Unrated option
def filtering_rating_function(books, ratingFilter):
    Filterinformation = []

    if ratingFilter.lower() == "all ratings":
        for BOOK in books:
            Filterinformation.append(BOOK)

    else:
        for BOOK in books:
            if ratingFilter.lower() == str(BOOK["rating"]).lower(): # the dropdown gives text and the stored rating can be a number becaus of that  both go through str()
                Filterinformation.append(BOOK)
    return Filterinformation




#################################################################




#Sorting Code 
## https://www.youtube.com/watch?v=D3JvDWO-BY4
## https://realpython.com/videos/sorting/

# every column gets its own little function that tells sorted() what to sort by
# sorted() calls these once for every book

# returns the title in lowercase so capital letters dont change the oder
# https://www.youtube.com/watch?v=daefaLgNkw0
def get_sort_alpha(bookSort):


    return bookSort["title"].lower()


def author_key(bookSort):
    return bookSort["author"].lower()




def statusSort(bookSort):
    return bookSort["status"].lower()

# turns the rating into a number so it can be sorted
# "Unrated" is text and would crash the comparison, so I made it 0
def SortRating(bookSort):
    rating = bookSort["rating"]
    print(rating)

    if rating == "Unrated":
        return 0
    # not sure if this else is needed but it works
    else:
        return float(rating)

# same as SortRating but for the online rating
# Unrated, empty and None are all 0 so float() doesn't crash
def online_rating_num(bookSort):
    rating = bookSort["online_rating"]
    if rating == "Unrated":
        return 0
    
    if rating == "":
        return 0
    if rating == None:
        return 0

    return float(rating)



#https://docs.python.org/3/howto/sorting.html used for keys 
# field = the column that got clicked, descending = True if it should go high to low / Z to A
# each column uses its key function from above, then sorts normal or reversed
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
        sortedBook = sorted(books, key=SortRating, reverse = descending)
    # if it's some other column, just return the books as they were
    else:
        sortedBook = books
    
    return sortedBook

# G
