# OTP Generator in Python

import random

def generate_otp(length=6):
    otp = ""
    
    for i in range(length):
        otp += str(random.randint(0, 9))
    
    return otp

# Generate OTP
otp = generate_otp()

print("Generated OTP:", otp)
