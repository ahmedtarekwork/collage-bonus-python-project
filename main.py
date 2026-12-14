from utils.utils import show_msg, check_user_input

# importing options
from options.manage_books_option import render_manage_books_option
from options.manage_members_option import render_manage_members_option
from options.borrow_book_option import render_borrow_book_option
from options.return_book_option import render_return_book_option
from options.search_option import render_search_option
from options.reports_option import render_reports_option

books = []
members = []

while True:
    print("""===== Smart Library =====

  1. Manage Books
  2. Manage Members
  3. Borrow a Book
  4. Return a Book
  5. Search
  6. Reports
  7. Save & Exit
""")

    try:
        choice = check_user_input("Choose: ", "You must enter a valid number in range 1-7 only")

        if choice > 7 or choice <= 0:
            show_msg("You must enter a valid number in range 1-7 only")
            continue

        if choice == 1: 
            try:
                render_manage_books_option()
            except ValueError as error_msg:
                show_msg(str(error_msg))
                render_manage_books_option()

        if choice == 2:
            try:
                render_manage_members_option()
            except ValueError as error_msg:
                show_msg(str(error_msg))
                render_manage_members_option()

        if choice == 3:
            try:
                render_borrow_book_option()
            except ValueError as error_msg:
                show_msg(str(error_msg))
                render_borrow_book_option()

        if choice == 4:
            try:
                render_return_book_option()
            except ValueError as error_msg:
                show_msg(str(error_msg))
                render_return_book_option()

        if choice == 5:
            try:
                render_search_option()
            except ValueError as error_msg:
                show_msg(str(error_msg))
                render_search_option()

        if choice == 6:
            try:
                render_reports_option()
            except ValueError as error_msg:
                show_msg(str(error_msg))
                render_reports_option()

        if choice == 7:
            show_msg("Thanks for using our Smart Library System")
            break
    except ValueError as error_msg:
        show_msg(str(error_msg))