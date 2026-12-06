## Nayal's Section




#books = [{"title": "Test", "author": "Me", "status": "Reading", "rating": 5}]





## Searching Code 

# goes through every book and keeps the ones where the search text is in the title or the author
# returns a new list with only the matching books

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

# keeps only the books that match the status picked in the dropdown
# "all statuses" is the exact text the gui sends when no status is picked, so every book is kept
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

# works like the status filter but checks the rating instead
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

# each column has its own small function that returns the value sorted() should use for that column
# sorted() calls these once for every book

# returns the title in lowercase so capital letters dont change the oder
# https://www.youtube.com/watch?v=daefaLgNkw0
def get_sort_alpha(bookSort):


    return bookSort["title"].lower()


def author_key(bookSort):
    return bookSort["author"].lower()




def statusSort(bookSort):
    return bookSort["status"].lower()

# returns the persnal rating as a number
# "Unrated" is text and cant be compared with numbers, so it counts as 0 and sorts to the bottom
def SortRating(bookSort):
    rating = bookSort["rating"]
    print(rating)

    if rating == "Unrated":
        return 0
    # not sure if this else is needed but it works
    else:
        return float(rating)

# returns the online rating as a number
# "Unrated" is  an empty string and None all count as 0 so float() doesnt crash on them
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
# field is the column that was clicked and descending is True for high to low or Z to A
# each column picks its key function above adn from that it sorts forwards or backwards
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
    # if the column name isnt one of the above then it return the books in their original order
    else:
        sortedBook = books
    
    return sortedBook

# G
