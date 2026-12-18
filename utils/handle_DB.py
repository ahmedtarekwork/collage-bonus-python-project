from csv import DictReader, DictWriter
from os import path
from utils.utils import show_msg

allowed_db_types = {"book": ["id", "title", "author", "category", "copies", "borrowing_count"], "member": ["id", "name", "phone", "current_borrowed_books", "total_fines"]}
database_file_paths = {
    "book": "DB/BOOKS_DATABASE.csv",
    "member": "DB/MEMBERS_DATABASE.csv"
}
def DB_not_found_error_msg(DB_type):
    show_msg(f"'{DB_type}' Database has some problems right now, try again later")

def get_single_row_from_DB(DB_type, id):
    try:
        data = get_DB_data(DB_type)

        if not data: return

        for item in data:
            if item["id"] == id: return item
    except FileNotFoundError: raise FileNotFoundError()

def get_DB_data(DB_type):
    DB_type = DB_type.strip()
    database_path = database_file_paths[DB_type]

    try:
        with open(database_path) as db:
            db.seek(0)
            return list(DictReader(db))
    except FileNotFoundError:
        DB_not_found_error_msg(DB_type)
        raise FileNotFoundError()

def add_DB_row(DB_type, data):
    DB_type = DB_type.strip()
    data = dict(list(filter(lambda pairs: pairs[1] if type(pairs[1]) != list else True, data.items())))
    data_keys_length = len(list(data.keys()))
    database_path = database_file_paths[DB_type]

    if DB_type not in allowed_db_types:
        return "ERROR: You must choose a valid DATABASE type only to insert in it"

    if data_keys_length == 0 or data_keys_length != len(allowed_db_types[DB_type]): 
        return "ERROR: You must enter all required values"

    # TODO: make it nested loop later
    for key in allowed_db_types[DB_type]:
        if key not in data.keys(): 
            return f"ERROR: '{key}' is missing"

    with open(database_path, "a") as db:
        writer = DictWriter(db, fieldnames=allowed_db_types[DB_type])

        if path.getsize(database_path) == 0: writer.writeheader()

        writer.writerow(data)

    return "SUCCESS: data added successfully to the DB"

def edit_DB_row(DB_type, id, data):
    try:
        DB_type = DB_type.strip()
        data = dict(list(filter(lambda pairs: pairs[1], data.items())))

        database_path = database_file_paths[DB_type]

        rows = []
        selected_row = None

        data_keys_length = len(list(data.keys()))

        if DB_type not in allowed_db_types:
            return "ERROR: You must choose a valid DATABASE type only to insert in it"

        if data_keys_length == 0: return "ERROR: You must enter at least one value to update it"

        if not id: return "ERROR: ID is missing"

        if type(id) != str: return "ERROR: Please enter a valid ID"

        if "id" in data.keys(): return "ERROR: You can't edit the ID"

        # TODO: make it nested loop later
        for key in data.keys():
            if key not in allowed_db_types[DB_type]: 
                return f"ERROR: '{key}' isn't assign to the '{DB_type}' schema"

        with open(database_path) as db:
            db.seek(0)
            rows = list(DictReader(db))


        for row in rows: 
            if row["id"] == id: selected_row = row

        if not selected_row: return "ERROR 404: item with given ID not found"


        selected_row = {**selected_row, **data}
        rows = map(lambda row: selected_row if row["id"] == id else row, rows)

        with open(database_path, "w") as db:
            writer = DictWriter(db, fieldnames=allowed_db_types[DB_type])
            writer.writeheader()
            writer.writerows(rows)

        return "SUCCESS: data updated successfully, You can make another update"
    except FileNotFoundError:
        DB_not_found_error_msg(DB_type)
        raise FileNotFoundError()

def delete_DB_row(DB_type, id):
    try:
        DB_type = DB_type.strip()
        database_path = database_file_paths[DB_type]

        if DB_type not in allowed_db_types:
            return "ERROR: You must choose a valid DATABASE type only to insert in it"

        if not id: return "ERROR: ID is missing"

        if type(id) != str: return "ERROR: Please enter a valid ID"

        books = None
        selected_book = None

        with open(database_path) as db:
            db.seek(0)
            books = list(DictReader(db))

        for book in books: 
            if book["id"] == id: selected_book = book

        if not selected_book: return "ERROR 404: item with given ID not found"

        books = filter(lambda book: book["id"] != id, books)

        with open(database_path, "w") as db:
            writer = DictWriter(db, fieldnames=allowed_db_types[DB_type])
            writer.writeheader()
            writer.writerows(books)

        return "SUCCESS: row removed successfully, You can make another remove operation"
    except FileNotFoundError:
        DB_not_found_error_msg(DB_type)
        raise FileNotFoundError()
