import mysql.connector 
from datetime import datetime 
from datetime import timedelta 
x= mysql.connector.connect(host='localhost', 
                           user='root', 
                           password='', port=3306) 
cursor=x.cursor() 
cursor.execute("Show databases") 
p = cursor.fetchall() 
if ("library", ) not in p: 
    cursor.execute("Create database library") 
cursor.execute("Use library") 
cursor.execute("Show tables") 
p = cursor.fetchall() 
if ("books", ) and ("members",) not in p: 
    cursor.execute("Create table books(book_id int(3),Title varchar(50),Author varchar(50),Status varchar(15))") 
    cursor.execute("Create table members(mem_id int auto_increment primary key,Name varchar(50),book_rented varchar(50),date_rented date,date_return date)") 

def view_books(): 
    print("\n------VIEW BOOKS SCREEN------") 
    cursor.execute("select * from books") 
    r=cursor.fetchall() 
    for i in r: 
        print(i) 

def view_members(): 
    print("\n------VIEW MEMBERS SCREEN------") 
    cursor.execute("select * from members") 
    r=cursor.fetchall() 
    for i in r: 
        print(i) 

def add_books(): 
    d = "y" 
    while d == "y": 
        print("\n------ADD BOOKS SCREEN------") 
        title = input("Enter book title: ") 
        author = input("Enter book author: ") 
        status = 'Not rented'  
       bid = input("Enter book id: ") 
        add = "insert into books(book_id,Title,Author,Status) values(%s,%s,%s,%s)" 
        val = (bid,title,author,status) 
        cursor.execute(add,val) 
        x.commit() 
        print("Book added successfully.") 
        d=input("Press y to add more books: ") 

def add_member(): 
    print("\n------ADD MEMBER SCREEN------") 
    d = "y" 
    while d == "y": 
        name=input("Enter name:") 
        br = '-' 
        dr = None 
        drr = None 
        am = "insert into members(Name,book_rented,date_rented,date_return) values(%s,%s,%s,%s)" 
        vm = (name,br,dr,drr) 
        cursor.execute(am,vm) 
        x.commit() 
        print("Member added successfully. Please take note of your member ID.") 
        print("\n------VIEW MEMBERS SCREEN------") 
        cursor.execute("select * from members") 
        r=cursor.fetchall() 
        for i in r: 
            print(i) 
        d=input("Press y to add more members: ") 

def change_books(): 
    print("\n------CHANGE BOOK DETAILS SCREEN------") 
    print('1. Book Title') 
    print('2. Book Author') 
    choice = int(input('Enter your choice: ')) 
    cursor.execute("select * from books") 
    r=cursor.fetchall() 
    for i in r: 
        print(i) 
    field= '' 
    if choice == 1: 
        field = 'Title' 
    if choice == 2: 
        field = 'Author' 
    bid = input("Enter book id: ") 
    value= input("Enter new changes: ") 
    sql = "update books set %s = '%s' where book_id = '%s';"%(field, value,bid) 
    cursor.execute(sql) 
    print("Book details changed successfully.") 

def rent_book(): 
    print("\n------BOOK ISSUE SCREEN------") 
    bname=input("Enter book name: ") 
    mid=input("Enter member id: ") 
    s="select Status from books where Title = '%s'"%bname 
    cursor.execute(s) 
    r=cursor.fetchall() 
    if r[0][0] == 'Not rented': 
        sql="update books set Status='Rented' where Title = '%s';"%bname 
        cursor.execute(sql) 
        dr = datetime.today() 

        dr2= dr.strftime('%Y-%m-%d') 
        s2="update members set book_rented='%s' where mem_id=%s;"%(bname,mid) 
        cursor.execute(s2) 
        s2="update members set date_rented = '%s'where mem_id=%s;"%(dr2,mid) 
        cursor.execute(s2) 
        ed = dr + timedelta(days=7) 
        ed = ed.strftime('%Y-%m-%d') 
        s2="update members set date_return = '%s'where mem_id=%s;"%(ed,mid) 
        cursor.execute(s2) 
        print("Your issue date is: ",dr2) 
        print("Your return date is: ",ed) 

        print("Book successfully issued!") 
    else: 
        print("Book not available.") 

def return_book(): 
    print("\n------RETURN BOOK SCREEN------") 
    bname=input("Enter book name: ") 
    mid=input("Enter member id: ") 
    s="select date_return from members where mem_id=%s"%mid 
    cursor.execute(s) 
    r=cursor.fetchall() 
    dr = datetime.today() 
    dr2= dr.strftime('%Y-%m-%d') 
    if 'r' >= 'dr2': 
        pass 
    else: 
       print("You have exceeded the date of return. You need to pay a fine of: Rs.500") 
    s="select Status from books where Title = '%s'"%bname 
    cursor.execute(s) 
    r=cursor.fetchall() 
    if r[0][0] == 'Rented': 
        sql="update books set Status='Not rented' where Title = '%s';"%bname 
        cursor.execute(sql) 
        s2="update members set book_rented='-' where mem_id=%s;"%mid 
        cursor.execute(s2) 
        print("Book successfully returned!") 
    else: 
        print("Something went wrong. Please check your details.") 

def search_book(field): 
        a = input("Enter %s Value: "%field) 
        sql = "select * from books where %s = '%s';"%(field,a) 
        cursor.execute(sql) 
        records = cursor.fetchall() 
        print("Search Result for %s: %s"%(field,a)) 
        for record in records: 
            print(record) 
