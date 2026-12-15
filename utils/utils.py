def check_empty_value(value, msg):
    if not value:
        show_msg(msg)
        return True

def show_msg(msg): 
    print(f"""
{"-" * len(msg)}
{msg}
{"-" * len(msg)}
""")

def check_user_input(input_msg, error_msg = "invalid input, please try again with correct value"):
    try:
        return int(input(input_msg))
    except ValueError:
      raise ValueError(error_msg)

def check_user_input_recursively(input_msg, error_msg = "invalid input, please try again with correct value"):
    final_error_msg = error_msg
    try:
        user_input = int(input(input_msg))
        if user_input < 0: 
            final_error_msg = "Invalid Input: negative numbers aren't allowed"
            raise ValueError()
        return user_input
    except ValueError:
        show_msg(final_error_msg)
        return check_user_input_recursively(input_msg, error_msg)