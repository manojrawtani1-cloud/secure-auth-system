import pyotp

def generate_totp_secret():
    return pyotp.random_base32()

def get_totp_uri(secret, email):
    totp = pyotp.TOTP(secret)
    return totp.provisioning_uri(name=email, issuer_name="Internee.pk Security")

def verify_totp(secret, token):
    totp = pyotp.TOTP(secret)
    return totp.verify(token)