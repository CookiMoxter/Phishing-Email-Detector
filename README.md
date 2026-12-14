# Phishing-Email-Detector

## Project Description

The program would let a user enter or paste an email and scan it for common signs of phishing. The application analyzes email content for common phishing indicators, including suspicious keywords, requests for sensitive information, and potentially dangerous URLs. Based on the detected indicators, the program calculates a risk score and classifies the email as Low, Medium, or High Risk.

The application includes a graphical user interface that allows users to paste email content and receive detailed analysis results. It also provides security recommendations based on the risk classification. The goal of this project is to help users recognize potential phishing threats and make more informed cybersecurity decisions.


## Project Files & Additional Documentation

- phishing_detector.py — Contains the phishing detection functions, risk scoring system, and command-line interface.
- phishing_gui.py — Contains the graphical user interface and displays analysis results.
- README.md — Contains project information and documentation.
- [User Guide](USER_GUIDE.md) - Provides detailed instructions on application.
- [Testing Documentation](TESTING.md) - Functional testing results and performance metrics.

## Installation and Setup

### Requirements

- Python 3
- Tkinter
- Git (optional, for cloning the repository)

The application uses Python standard library modules.
No additional third-party Python packages are required.

### Clone the Repository

    git clone https://github.com/CookiMoxter/Phishing-Email-Detector.git

Navigate to the project directory:

    cd Phishing-Email-Detector

### Run the Application

To launch the graphical interface:

    python3 phishing_gui.py

To run the command-line version:

    python3 phishing_detector.py


## How to Use

1. Launch the application.
2. Paste the email content into the input box.
3. Click the Analyze Email button.
4. Review the phishing risk score and classification.
5. Review the detected indicators and security recommendation.
6. Click Clear to reset the application and analyze another email.

Users can also press Command + Enter on macOS or
Control + Enter while inside the email input box.


## Application Preview

![Phishing Email Detector Interface](application_preview.png)


## Project Motivation

Phishing is a common cybersecurity threat that can lead to
credential theft, unauthorized access, financial losses,
and data breaches. Individuals may have difficulty
recognizing suspicious emails, especially when attackers
use convincing language or misleading links.

This project was developed to promote cybersecurity
awareness and provide users with a simple tool for
identifying common phishing indicators.


## Phishing Risk Scoring System

The Application calculates a phishing risk score based on the warning
signs detected within an email.

| Indicator | Points per Detection |
|---|---:|
| Suspicious keyword or phrase | 1 |
| Sensitive information request | 3 |
| URL warning sign | 2 |

The total score determines the risk classification.

| Risk Score | Risk Level |
|---|---|
| 0–2 | Low Risk |
| 3–6 | Medium Risk |
| 7 or higher | High Risk |

The application provides security recommendations based on
the assigned risk level. The risk score represents detected indicators rather than
a statistical probability that an email is malicious. 


## Limitations

The application uses predefined rules to identify potential phishing indicators. Legitimate emails may contain suspicious characteristics, while some phishing emails may not contain any detectable indicators. The application does not guarantee that an email is safe or malicious. The risk scoring system is not a verified probability of phishing.

## Software Testing

A total of 24 functional test cases were conducted to
evaluate the application's functionality, reliability,
input validation, and graphical interface.

All 24 functional tests passed.

Classification performance was evaluated separately using
five legitimate and five simulated phishing emails.
Medium and High Risk classifications were treated as
positive phishing alerts.

| Performance Metric | Result |
|--------------------|--------|
| Functional Test Pass Rate | 100% |
| Classification Accuracy | 80% |
| Precision | 80% |
| Recall | 80% |
| F1 Score | 80% |
| Specificity | 80% |
| False Positive Rate | 20% |
| False Negative Rate | 20% |

These classification results are based on a small synthetic
dataset and do not represent verified real-world performance.


## Technologies and Tools

- Python: Main programming language used to develop the application.
- Regular Expressions(re): Planned for identifying patterns and extracting URLs.
- urllib.parse: Planned for examining suspicious links.
- Tkinter: Developing a graphical user interface.
- ScrolledText: Scrollable input and results sections
- ipaddress: IP address detection
- Visual Studio Code: Code editor used for development and testing.
- Git and GitHub: Used for version control and tracking project progress.


## Features

- Email input and validation
- Suspicious keyword and phrase detection
- Case-insensitive text analysis
- Sensitive information request detection
- Suspicious URL detection and analysis
- Phishing risk scoring system
- Low, Medium, and High Risk classification
- Explanations of detected phishing indicators
- Risk based security recommendations
- Graphical user interface using Tkinter
- Color-coded risk classifications
- Scrollable email input and analysis results
- Clear button and keyboard shortcuts
- Testing and debugging


## Privacy and Security

The application analyzes email content locally and does
not require an internet connection for its detection
functions. It does not visit URLs contained within emails
or transmit email content to external services.


## Disclaimer

This application was developed for educational and
cybersecurity awareness purposes. Its analysis does not
guarantee that an email is safe or malicious and should
not replace professional email security solutions.


## Developer

Nicholas Dumlao

University at Albany | CINF 505