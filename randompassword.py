import random
import string

def generate_password(length=12):
    chars = string.ascii_letters + string.digits
    password_list = list(chars)
    random.shuffle(password_list)

    password = ''.join(random.choice(password_list) for _ in range(length))
    return password

print("This is the random password: ", generate_password())