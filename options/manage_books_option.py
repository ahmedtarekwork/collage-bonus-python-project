from utils.handle_DB import allowed_db_types, add_DB_row, edit_DB_row, delete_DB_row
from utils.utils import check_user_input, show_msg, check_user_input_recursively
from uuid import uuid4 as uid

def add_new_book():
    try:
        book_data = {
            "id": uid(),
            "title": input("Enter a book title: "),
            "author": input("Enter a book author: "),
            "category": input("Enter a book category: "),
            "borrowing_count": "0"
        }
        book_data["copies"] = str(check_user_input_recursively("How many books do you have?: ", "Invalid Input: You must enter an integer number only"))

        response = add_DB_row("book", book_data)

        show_msg(response)
        render_manage_books_option()
    except:pass

def render_allowed_properties_to_update():
    msg = f"""
-----------------------------------------
which property that you want to update?
-----------------------------------------
"""
    properties_list = list(filter(lambda property: property != "id", allowed_db_types["book"]))
    for i, property in enumerate(properties_list): 
        msg += f"{str(i + 1)}. {property}\n"
    msg += "5- go back"
    print(msg)

    error_msg = f"you must enter number in range 1-{len(properties_list)+1}"
    property_index = check_user_input("choice: ", error_msg)
    if property_index > len(properties_list) + 1 or property_index <= 0: 
        show_msg(error_msg)
        render_allowed_properties_to_update()
        return

    if property_index == len(properties_list) + 1: 
        render_manage_books_option()
        return

    changes = {}
    selected_property = properties_list[property_index - 1]
    enter_new_value_msg = f"Enter a new value for '{selected_property}': "

    changes[selected_property] = check_user_input_recursively(enter_new_value_msg, "Invalid Input: You must enter an integer number only") if selected_property == "copies" else input(enter_new_value_msg)

    return changes

def edit_book(book_id=""):
    try:
        if not book_id : 
            book_id = input("Enter book ID: ")

            if not book_id : 
                show_msg("you must enter the book ID")
                edit_book()
                return

        changes = render_allowed_properties_to_update()
        if not changes: return

        response = edit_DB_row("book", book_id, changes)

        show_msg(response)
        edit_book(book_id)
    except: pass

def delete_book():
    try:
        book_id = input("Enter book ID: ")
        if not book_id : 
            show_msg("you must enter a book id")
            delete_book()
            return

        response = delete_DB_row("book", book_id)
        
        show_msg(response)
        render_manage_books_option()
    except: pass

def render_manage_books_option():
    try:
        print("""
        ===== Manage Books =====

        1. Add a new book
        2. edit an existing book
        3. delete a Book
        4. Return to the main menu
""")
        choice = check_user_input("Choose: ", "You must enter a valid number in range 1-4 only")

        if choice == 1: add_new_book()
        if choice == 2: edit_book()
        if choice == 3: delete_book()
           
    except ValueError as error_msg:
        show_msg(str(error_msg))
        render_manage_books_option()
