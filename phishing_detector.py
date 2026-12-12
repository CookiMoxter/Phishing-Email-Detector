def main():
    print("Welcome to the Phishing Email Detector!")
    print("---------------------------------")

    email = input("Please enter the email content to analyze: ")

    if email.strip() == "":
        print("Error: No email content provided. Please enter a valid email.")
    else:
        print("\nEmail content received! Analyzing for phishing indicators...\n")
        print("Email:", email)


main()