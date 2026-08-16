import bcrypt


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt).decode()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode(), hashed_password.encode())


if __name__ == "__main__":
    password = "Rikkei@123"
    hashed_password = hash_password(password)

    print(hashed_password)
    print(verify_password("Rikkei@123", hashed_password))
    print(verify_password("Rikkei@456", hashed_password))