# Phishing Email Detector
# Developer: Nicholas Dumlao
# Course: CINF 505 - Software Engineering
# University at Albany
# Description: Analyzes email content for potential phishing indicators

import re
from urllib.parse import urlparse
import ipaddress


# Detect common phishing keywords in the email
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


# Identify requests for sensitive information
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


# Analyze URLs for suspicious characteristics
def detect_suspicious_urls(email):
    urls = re.findall(r'https?://[^\s<>"\']+', email, re.IGNORECASE)

    suspicious_urls = []

    shortened_domains = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "ow.ly"
    ]

    suspicious_words = [
        "login",
        "verify",
        "password",
        "secure",
        "account",
        "update",
    ]

    for url in urls:
        url = url.rstrip(".,;!?)")
        reasons = []

        try:
            parsed_url = urlparse(url)
            domain = parsed_url.hostname or ""
        except ValueError:
            suspicious_urls.append((url, ["Invalid URL format"]))
            continue

        if not domain:
            suspicious_urls.append((url, ["Missing domain name"]))
            continue

        if parsed_url.scheme.lower() == "http":
            reasons.append("Uses HTTP instead of HTTPS")

        try:
            ipaddress.ip_address(domain)
            reasons.append("Uses an IP address instead of a domain name")
        except ValueError:
            pass

        for short_domain in shortened_domains:
            if domain == short_domain or domain.endswith("." + short_domain):
                reasons.append("Uses a URL shortening service")
                break

        for word in suspicious_words:
            if word in url.lower():
                reasons.append("Contains suspicious word: " + word)

        if reasons:
            suspicious_urls.append((url, reasons))

    return suspicious_urls


# Calculate the total risk score using weighted indicators
def calculate_risk_score(keywords, sensitive_info, suspicious_urls):
    risk_score = 0

    risk_score += len(keywords) * 1
    risk_score += len(sensitive_info) * 3

    for url, reasons in suspicious_urls:
        risk_score += len(reasons) * 2

    return risk_score


# Determine the risk level based on the total score
def classify_risk(risk_score):
    if risk_score <= 2:
        return "Low Risk"
    elif risk_score <= 6:
        return "Medium Risk"
    else:
        return "High Risk"


# Provide security recommendations based on the risk level
def get_recommendation(risk_level):
    if risk_level == "Low Risk":
        return "The email appears to have few or no phishing indicators. Remain cautious when interacting with the email."
    elif risk_level == "Medium Risk":
        return "The email contains some potential phishing indicators. Verify the sender's authenticity and avoid clicking on any links or providing sensitive information."
    else:
        return "The email appears to be a high-risk phishing attempt. Avoid clicking links, downloading attachments, or providing personal information. Consider reporting the email."

    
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

        suspicious_urls = detect_suspicious_urls(email)

        if suspicious_urls:
            print("\nWarning:Suspicious URLs detected:")

            for url, reasons in suspicious_urls:
                print("\nURL:", url)

                for reason in reasons:
                    print("-", reason)
        else:
            print("\nNo suspicious URLs detected. The email appears to be safe.")

        risk_score = calculate_risk_score(
            detected_keywords,
            detected_sensitive_info,
            suspicious_urls
        )

        risk_level = classify_risk(risk_score)
        recommendation = get_recommendation(risk_level)

        print("\n---------------------------------")
        print("Phishing Risk Analysis Results")
        print("---------------------------------")
        print("Phishing Risk Score:", risk_score)
        print("Phishing Risk Level:", risk_level)
        print("\nRecommendation:", recommendation)
        print("----------------------------------")
        print("Note: A higher score indicates a higher likelihood of the email being a phishing attempt.")
        print("Note: This analysis does not guarantee that the email is safe or malicious.")
        print("----------------------------------")


# Run the command-line version of the application
if __name__ == "__main__":
    main()