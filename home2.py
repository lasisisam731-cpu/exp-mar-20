import random
import string

def generate_password(length=12):

    lowercase_chars = string.ascii_lowercase
    password_list = [random.choice(lowercase_chars) for _ in range(length)]
    random.shuffle(password_list)
    password = ''.join(password_list)
    return password

password = generate_password(12)
print(f"Generated Password: {password}")
