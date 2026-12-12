def detect_keywords(email):
    suspicious_keywords = [
        "urgent",
        "act immediately",
        "verify your account",
        "account suspended",
        "click here",
        "limited time",
        "immediate action",
        "account locked",
        "unusual activity",
        "final warning"
    ]

    detected_keywords = []

    for keyword in suspicious_keywords:
        if keyword in email.lower():
            detected_keywords.append(keyword)

    return detected_keywords


def detect_sensitive_info(email):
    sensitive_phrases = [
        "verify your password",
        "enter your password",
        "confirm your password",
        "social security number",
        "credit card number",
        "bank account number",
        "confirm your identity",
        "update your payment information",
        "provide your personal information",
        "enter your pin",
        "provide your login credentials",
        "confirm your billing information"
   ]

    detected_sensitive_info = []

    for phrase in sensitive_phrases:
        if phrase in email.lower():
            detected_sensitive_info.append(phrase)

    return detected_sensitive_info


def main():
    print("Welcome to the Phishing Email Detector!")
    print("---------------------------------")

    email = input("Please enter the email content to analyze: ")

    if email.strip() == "":
        print("Error: No email content provided. Please enter a valid email.")
    else:
        print("\nEmail content received! Analyzing for phishing indicators...\n")
        print("Email:", email)

        detected_keywords = detect_keywords(email)

        if detected_keywords:
            print("\nWarning: Suspicious keywords detected:")

            for keyword in detected_keywords:
                print("-", keyword)
        else:
            print("\nNo suspicious keywords detected. The email appears to be safe.")

        detected_sensitive_info = detect_sensitive_info(email)

        if detected_sensitive_info:
            print("\nWarning: Sensitive information requests detected:")

            for phrase in detected_sensitive_info:
                print("-", phrase)

        else:
            print("\nNo sensitive information requests detected. The email appears to be safe.")

main()