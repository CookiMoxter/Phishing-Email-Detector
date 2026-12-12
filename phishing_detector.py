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
            

main()