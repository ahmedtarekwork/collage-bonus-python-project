from utils.utils import show_msg, check_empty_value
from utils.handle_DB import get_single_row_from_DB, edit_DB_row
import json
from datetime import date, datetime

def calculate_fine(member_books, book_id):
    returned_book = None
    for book in member_books: 
        if book["book_id"] == book_id:
            returned_book = book
            break

    if not returned_book: return

    borrow_date = datetime.strptime(returned_book["borrow_date"], "%Y-%m-%d").date()
    duration = (date.today() - borrow_date).days
    delay =  0 if duration - 14 < 0 else duration - 14
    fine = 5 * delay

    print(f"""
Borrow Date: {borrow_date}
Book was with you for: {duration} days
Allowed Duration: 14 days
delayed for: {delay} days
fine: 5 EGP * {delay} days = {fine} EGP
""")
    return fine

def return_book(member, book_id):
    member_books = json.loads(member["current_borrowed_books"])

    books_IDs = map(lambda book: book["book_id"], member_books)
    if book_id not in books_IDs: return "ERROR: You didn't even borrow this book"

    new_books_list = list(filter(lambda book: book["book_id"] != book_id, member_books))

    fine = int(member["total_fines"]) + calculate_fine(member_books, book_id)
    return edit_DB_row("member", member["id"], {"current_borrowed_books": json.dumps(new_books_list), "total_fines": str(fine)})

def render_return_book_option():
    try:
        member_id = input("Member ID: ")
        if check_empty_value(member_id, "Member ID is required"): return

        member = get_single_row_from_DB("member", member_id)
        if not member: return show_msg("ERROR: Member with given ID not found")
        
        book_id = input("Book ID: ")
        if check_empty_value(book_id, "Book ID is required"): return

        book = get_single_row_from_DB("book", book_id)
        if not book: return show_msg("ERROR: Book with given ID not found")

        response = return_book(member, book_id)
        show_msg("Book returned successfully" if response.startswith("SUCCESS") else response)

        edit_DB_row("book", book_id,{"copies": int(book["copies"]) + 1})

    except ValueError: show_msg("ERROR: something went wrong while trying to return the book, try again later")
    except FileNotFoundError: pass