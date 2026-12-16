from utils.utils import show_msg, check_empty_value
from utils.handle_DB import get_single_row_from_DB, edit_DB_row
import json
from datetime import date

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

        if book_id in map(lambda book: book["book_id"], member_books): return show_msg("You already borrowed this book, You can't borrow it again")

        if len(member_books) >= 3: return show_msg(f"You have {len(member_books)} books, maximum is 3, return some books to borrow this book")

        if not int(book["copies"]): return show_msg("لإhere aren't any available copies from this book, come again later")

        borrowed_book_info = {"book_id": book_id, "borrow_date": str(date.today())}
        response = edit_DB_row("member", member_id,{"current_borrowed_books": json.dumps([*member_books, borrowed_book_info] if len(member_books) else [borrowed_book_info])})
        show_msg("book borrowed successfully" if response.startswith("SUCCESS") else response)

        edit_DB_row("book", book_id,{"borrowing_count": int(book["borrowing_count"]) + 1, "copies": str(int(book["copies"]) - 1)})

    except ValueError: show_msg("something went wrong in DATABASE after you borrowed the book")
    except FileNotFoundError: pass