def name_validation():
    while True:
        try:
            name = input("Enter your name: ")
            if name and not name.isdigit() and name.strip():
                break
                
            else:
                print("Please enter a valid name (non-empty and not an integer).")
        except :
            print("wrong name")
    return name

def email_validation():
    while True:
        try:
            email = input("Enter your email: ") 
            if '@' in email and '.' in email:
                username, domain = email.split('@', 1)
                if username and domain:
                    if '.' in domain:
                        x, y = domain.split('.', 1)
                        if x and y:
                            break
            print("Please enter a valid email address.")
        except ValueError:
            print("format should be name@domain.com")
    return email