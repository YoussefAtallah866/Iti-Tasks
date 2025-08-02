def get_valid_name():
    while True:
        name = input("Enter your name: ")
        if name and not name.isdigit() and name.strip():
            return name
        else:
            print("Please enter a valid name (non-empty and not an integer).")


def get_valid_email():
    while True:
        email = input("Enter your email: ")
        if '@' in email and '.' in email:
            try:
                username, domain = email.split('@')
                x, y = domain.split('.')
                if username and x and y:
                    return email
            except ValueError:
                pass 
        print("Please enter a valid email address.")
