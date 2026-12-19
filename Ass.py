import re

def clean_name(name):
    name = name.strip()
    name = re.sub(r'\s+', ' ', name)
    name = name.title()
    return name

def clean_phone(phone):
    phone = phone.strip()
    phone = re.sub(r'\s+', '', phone)

    if phone.startswith("+20"):
        phone = "0" + phone[3:]

    return phone

def clean_email(email):
    email = email.strip()
    email = re.sub(r'\s+', '', email)
    return email.lower()

def validate_phone(phone):
    errors = []

    if not phone.isdigit():
        errors.append("Phone number contains non-digit characters")

    if len(phone) != 11:
        errors.append("Invalid phone number length")

    if not phone.startswith(("010", "011", "012", "015")):
        errors.append("Invalid phone number prefix")

    return errors

def validate_email(email):
    errors = []

    if email.count("@") != 1:
        errors.append("Invalid email address")
        return errors

    username, domain = email.split("@")

    if not username or not domain or "." not in domain:
        errors.append("Invalid email address")

    if not email.endswith((".com", ".eg")):
        errors.append("Invalid email extension")

    return errors

def process_contacts():

    valid_contacts = []
    rejected_contacts = []

    total = 0

    with open("contacts_raw.txt", "r", encoding="utf-8") as file:

        for line in file:

            line = line.strip()

            if not line:
                continue

            total += 1

            parts = line.split(";")

            if len(parts) != 3:
                rejected_contacts.append(
                    f"{line} | Invalid record format"
                )
                continue

            name, phone, email = parts

            name = clean_name(name)
            phone = clean_phone(phone)
            email = clean_email(email)

            errors = []
            errors.extend(validate_phone(phone))
            errors.extend(validate_email(email))

            if len(errors) == 0:
                valid_contacts.append(
                    f"{name};{phone};{email}"
                )

            else:
                rejected_contacts.append(
                    f"{name};{phone};{email} | "
                    + ", ".join(errors)
                )

    with open("contacts_clean.txt", "w", encoding="utf-8") as file:

        for contact in valid_contacts:
            file.write(contact + "\n")

    with open("rejected.txt", "w", encoding="utf-8") as file:

        for contact in rejected_contacts:
            file.write(contact + "\n")

    valid = len(valid_contacts)
    rejected = len(rejected_contacts)

    print(f"Total: {total} | Valid: {valid} | Rejected: {rejected}")

if __name__ == "__main__":
    process_contacts()