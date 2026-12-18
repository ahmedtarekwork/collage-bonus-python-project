from utils.utils import show_msg, check_user_input
from utils.handle_DB import get_DB_data

def searchBy(term):
    search_str = input("what are you searching for?: ")
    allowed_search_terms = ["title", "author", "category"]
    if term not in allowed_search_terms: return f"'{term}' term isn't allowed"

    books = get_DB_data("book")
    filtered_books = list(filter(lambda book: search_str.lower() in book[term].lower(), books))

    if not len(filtered_books): 
        show_msg("No matched result with your search")
        # 'retrun' statment not for returning data, it will return None, but just for termenate the remaining function code
        return render_search_option()

    result = """
    ====== Search Result ======
"""

    for i, book in enumerate(filtered_books):
        result += f"{i + 1}. ID: {book["id"]}  -  NAME: {book["title"]}\n"

    print(result + "\n")

def render_search_option():
    print("""
    ========= Search By: =========
    1. Title
    2. Category
    3. Author
    4. Return to the main menu
""")

    try: 
        choice = check_user_input("Choose: ", [1, 4], "You must enter a valid number in range 1-4 only")
        
        if choice == 1: searchBy("title")
        if choice == 2: searchBy("category")
        if choice == 3: searchBy("author")
    except ValueError as error_msg:
        show_msg(str(error_msg))
        render_search_option()
    except FileNotFoundError: render_search_option()