from utils.utils import show_msg 
from utils.handle_DB import get_DB_data

def render_reports_option(): 
    try: 
        with open("report.txt", "w") as report_file:
            total_fines = 0

            members = get_DB_data("member")
            for member in members: total_fines += int(member["total_fines"])
            
            books = get_DB_data("book")
            books.sort(key=lambda book: int(book["borrowing_count"]), reverse=True)

            final_report_result = """=========Smart Library System========

"""
            for i, book in enumerate(books): final_report_result += f"{i + 1}. {book["title"]}: {book["borrowing_count"]}\n"

            final_report_result += f"""__________________________________

total fines: {total_fines} EGP"""

            report_file.write(final_report_result)
        show_msg("report generated successfully at file report.txt 'next to main.py file' ")

    except ValueError as error_msg: show_msg(str(error_msg))
