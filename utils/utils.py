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

def check_user_input(input_msg, range, error_msg = "invalid input, please try again with correct value"):
    try:
        choice =  int(input(input_msg))

        if choice > range[1] or choice <= (range[0] - 1):
            raise ValueError(f"You must enter a valid number in range {str(range[0])}-{str(range[1])} only"                ) 

        return choice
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