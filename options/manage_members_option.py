from utils.handle_DB import add_DB_row, get_DB_data, get_single_row_from_DB
from utils.utils import check_user_input, show_msg, check_user_input_recursively
from uuid import uuid4 as uid

def add_new_member():
    try:
        member_data = {
            "id": uid(),
            "name": input("Enter the member name: "),
            "current_borrowed_books": []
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
            print("Member ID is required")
            get_member_current_borrowed_books()

        members_list = get_DB_data("member")
        selected_member = None

        for member in members_list: 
            if member["id"] == member_id:
                selected_member = member
                break

        if not selected_member:
            print("member with given ID not found")
            return render_manage_members_option()

        books_list = selected_member["current_borrowed_books"].replace("[", "").replace("]", "").split(",")

        for i, bookID in enumerate(books_list): 
            book_data = get_single_row_from_DB('book', bookID.strip())
            msg = f"{str(i + 1)}- "

            if not book_data: 
                msg += "book with given ID not found"
                continue

            msg += book_data['title']
            print(msg)

        render_manage_members_option()
    except: pass

def render_manage_members_option():
    try:
        print("""
        ===== Manage Members =====

        1. Add a new member
        2. show member current borrowed books
        3. Return to the main menu
""")

        choice = check_user_input("Choose: ", "You must enter a valid number in range 1-3 only")

        if choice == 1: add_new_member()
        if choice == 2: get_member_current_borrowed_books()
    except ValueError as error_msg:
        show_msg(str(error_msg))
        render_manage_members_option()
