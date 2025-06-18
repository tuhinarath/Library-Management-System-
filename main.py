import library 
while True: 
    print("\nWELCOME TO THE LIBRARY!") 
    print("Do you want to:") 
    print("1. View list of all available books \n2. View member list \n3. Add books \n4. Add member \n5. Make changes to the booklist \n6. Rent a book \n7. Return a book \n8. Search a book \n9. Exit") 
    ch = int(input("Enter choice: ")) 
    if ch==1: 
        library.view_books() 
    elif ch==2: 
        library.view_members() 
    elif ch==3: 
        library.add_books() 
        library.view_books() 
    elif ch==4: 
        library.add_member() 
    elif ch==5: 
        library.change_books() 
        library.view_books() 
    elif ch==6: 
        library.view_books() 
        library.rent_book() 
    elif ch==7: 
        library.return_book() 
    elif ch==8: 
        print("\n------SEARCH BOOK SCREEN------") 
        print("Search by:\n1. Book ID\n2. Book name\n3. Book Author") 
        c=int(input("Enter choice: ")) 
        if c==1: 
            library.search_book('book_id') 
        elif c==2: 
            library.search_book('Title') 
        elif c==3: 
            library.search_book('Author') 
        else: 
            print("Invalid choice. Please try again.") 
    elif ch==9: 
        print("Thank you for visiting the library. Happy reading!") 
        break 
    else: 
        print("Invalid choice. Please try again.") 


