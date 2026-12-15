from utils.utils import show_msg
from utils.handle_DB import get_single_row_from_DB, edit_DB_row
import json

def check_empty_value(value, msg):
    if not value:
        show_msg(msg)
        return True

def render_borrow_book_option():
    try:
        member_id = input("Member ID: ")
        if check_empty_value(member_id, "Member ID is required"): return

        member = get_single_row_from_DB("member", member_id)
        if not member: return show_msg("ERROR: Member with given ID not found")
        
        book_id = input("Book ID: ")
        if check_empty_value(book_id, "Book ID is required"): return

        book = get_single_row_from_DB("book", book_id)
        if not book: return show_msg("ERROR: Book with given ID not found")

        member_books = json.loads(member["current_borrowed_books"])
        if len(member_books) >= 3: return show_msg(f"You have {len(member_books)} books, maximum is 3, return some books to borrow this book")

        response = edit_DB_row("member", member_id,{"current_borrowed_books": json.dumps([*member_books, book_id] if len(member_books) else [book_id])})

        show_msg("book borrowed successfully" if response.startswith("SUCCESS") else response)
    except ValueError as error_msg: show_msg(str(error_msg))
    except FileNotFoundError: pass