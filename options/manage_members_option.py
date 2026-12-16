from utils.handle_DB import add_DB_row, get_single_row_from_DB
from utils.utils import check_user_input, show_msg, check_user_input_recursively
from uuid import uuid4 as uid
import json

def add_new_member():
    try:
        member_data = {
            "id": uid(),
            "name": input("Enter the member name: "),
            "current_borrowed_books": json.dumps([]),
            "total_fines": "0"
        }
        member_data["phone"] = check_user_input_recursively("Enter the member phone: ", "Invalid Input: You must enter an integer phone number only")

        response = add_DB_row("member", member_data)

        show_msg(response)
        render_manage_members_option()
    except: pass

def get_member_current_borrowed_books(): 
    try:
        member_id = input("Enter member ID: ")

        if not member_id: 
            show_msg("Member ID is required")
            return get_member_current_borrowed_books()

        selected_member = get_single_row_from_DB("member", member_id)

        if not selected_member:
            show_msg("member with given ID not found")
            return render_manage_members_option()

        books_list = json.loads(selected_member["current_borrowed_books"])

        if not len(books_list): show_msg("This user doesn't have any borrowed books yet")
        else:
            print("\n")
            for i, book in enumerate(books_list): 
                book_data = get_single_row_from_DB('book', book["book_id"].strip())
                msg = f"{str(i + 1)}- "

                if not book_data: 
                    msg += "book with given ID not found"
                    continue

                msg += book_data['title']
                print(msg)

        render_manage_members_option()
    except FileNotFoundError: render_manage_members_option() 

def render_manage_members_option():
    try:
        print("""
        ===== Manage Members =====

        1. Add a new member
        2. show member current borrowed books
        3. Return to the main menu
""")

        choice = check_user_input("Choose: ", [1, 3], "You must enter a valid number in range 1-3 only")

        if choice == 1: add_new_member()
        if choice == 2: get_member_current_borrowed_books()
    except ValueError as error_msg:
        show_msg(str(error_msg))
        render_manage_members_option()
