# car_rental/utils/input_validation.py

def get_input_with_retry(prompt, cast_func=str, is_password=False, max_attempts=3):
    import getpass
    for _ in range(max_attempts):
        try:
            if is_password:
                value = getpass.getpass(prompt)
            else:
                value = input(prompt)
            if value == "":
                print("Input cannot be empty.")
                continue
            return cast_func(value)
        except Exception as e:
            print(f"Invalid input. {e}")
    print("Too many invalid attempts.")
    return None
