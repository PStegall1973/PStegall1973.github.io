########################################
#  This python module is responsible for
# generating password security
########################################

# module imports
import hashlib
import secrets
import hmac
import base64


# PBKDF2 password-hashing configuration
HASH_ALGORITHM = "sha256"
ITERATIONS = 600000
SALT_LENGTH = 16

# Create a salted PBKDF2 password hash
def hash_password(password):

    salt = secrets.token_bytes(SALT_LENGTH)

    password_hash = hashlib.pbkdf2_hmac(
        HASH_ALGORITHM,
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

    return {
        "algorithm": "pbkdf2_sha256",
        "iterations": ITERATIONS,
        "salt": base64.b64encode(salt).decode("utf-8"),
        "password_hash": base64.b64encode(password_hash).decode("utf-8")
    }

# Password Verification
def verify_password(password, stored_user):


    try:
        if stored_user.get("algorithm") != "pbkdf2_sha256":
            return False

        salt = base64.b64decode(
            stored_user["salt"],
            validate=True
        )

        stored_hash = base64.b64decode(
            stored_user["password_hash"],
            validate=True
        )

        iterations = stored_user["iterations"]

        if not isinstance(iterations, int) or iterations < 600000:
            return False

        calculated_hash = hashlib.pbkdf2_hmac(
            HASH_ALGORITHM,
            password.encode("utf-8"),
            salt,
            iterations
        )

        return hmac.compare_digest(calculated_hash, stored_hash)

    except (KeyError, TypeError, ValueError):
        return False
