import streamlit as st

st.title("Password Checker")
st.write("Check your password strength here")

# Single input (FIXED duplicate issue)
password = st.text_input("Enter the password", type='password')


# Validation functions
def has_min_length(password, min_len=8):
    return len(password) >= min_len


def has_uppercase(password):
    for ch in password:
        if ch.isupper():
            return True
    return False


def has_lowercase(password):
    for ch in password:
        if ch.islower():
            return True
    return False


def has_digit(password):
    for ch in password:
        if ch.isdigit():
            return True
    return False


def has_special_char(password, special="!@#$%^&*"):
    for ch in password:
        if ch in special:   # FIXED
            return True
    return False


def analyse_password(password):
    strength = 0
    failed = []

    if has_min_length(password):
        strength += 1
    else:
        failed.append("Minimum length (8) required")

    if has_uppercase(password):
        strength += 1
    else:
        failed.append("At least one uppercase letter required")

    if has_lowercase(password):
        strength += 1
    else:
        failed.append("At least one lowercase letter required")

    if has_digit(password):
        strength += 1
    else:
        failed.append("At least one digit required")

    if has_special_char(password):
        strength += 1
    else:
        failed.append("At least one special character required (!@#$%^&*)")

    # FIXED logic
    if strength <= 2:
        flag = 'Weak'
    elif strength == 3:
        flag = 'Moderate'
    elif strength == 4:
        flag = 'Strong Enough'
    else:
        flag = 'Strong Max'

    return flag, strength, failed


# Button action
if st.button("Analyze password"):
    if password == "":
        st.warning("Please enter the password")
    else:
        flag, strength, failed = analyse_password(password)

        st.subheader("Result After Checking")
        st.success(f"Strength: {strength}/5")
        st.info(f"Rating: {flag}")

        if failed:
            st.error("Failed checks:")
            for item in failed:
                st.write(f"- {item}")
        else:
            st.success("All checks passed ✅")