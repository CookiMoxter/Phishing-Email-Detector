# Phishing-Email-Detector

## Project Description

The program would let a user enter or paste an email and scan it for common signs of phishing. The application analyzes email content for common phishing indicators, including suspicious keywords, requests for sensitive information, and potentially dangerous URLs. Based on the detected indicators, the program calculates a risk score and classifies the email as Low, Medium, or High Risk.

The application includes a graphical user interface that allows users to paste email content and receive detailed analysis results. It also provides security recommendations based on the risk classification. The goal of this project is to help users recognize potential phishing threats and make more informed cybersecurity decisions.


## Projet Files

- phishing_detector.py — Contains the phishing detection functions, risk scoring system, and command-line interface.
- phishing_gui.py — Contains the graphical user interface and displays analysis results.
- README.md — Contains project information and documentation.


## How to Run the Application

1. Ensure Python 3 and Tkinter are available on your computer.

2. Download or clone the project repository.

3. Open the project folder in Visual Studio Code.

4. Open the terminal and enter:

5. python3 phishing_gui.py

6. Paste the email content into the input box.

7. Click Analyze Email to view the results.

8. Click Clear to reset the application.


## Application Preview

![Phishing Email Detector Interface](application_preview.png)


## Phishing Risk Scoring System

The Application calculates a phishing risk score based on the warning
signs detected within an email.

| Indicator | Points per Detection |
|---|---:|
| Suspicious keyword or phrase | 1 |
| Sensitive information request | 3 |
| URL warning sign | 2 |

A higher score indicates more potential phishing indicators.
The scoring system is rule-based and does not guarantee
that an email is safe or malicious.


### Risk Classification

| Risk Score | Risk Level |
|---|---|
| 0–2 | Low Risk |
| 3–6 | Medium Risk |
| 7 or higher | High Risk |

The application provides security recommendations based on
the assigned risk level. These classifications are based on
predefined rules and are not a guarantee that an email is
safe or malicious.


## Limitations

The application uses predefined rules to identify potential phishing indicators. Legitimate emails may contain suspicious characteristics, while some phishing emails may not contain any detectable indicators. The application does not guarantee that an email is safe or malicious. The risk scoring system is not a verified probability of phishing.


## Technologies and Tools

- Python: Main programming language used to develop the application.
- Regular Expressions(re): Planned for identifying patterns and extracting URLs.
- urllib.parse: Planned for examining suspicious links.
- Tkinter: Developing a graphical user interface.
- ScrolledText: Scrollable input and results sections
- ipaddress: IP address detection
- Visual Studio Code: Code editor used for development and testing.
- Git and GitHub: Used for version control and tracking project progress.


## Completed Features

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


## Remaining Development Plans

- Conduct comprehensive testing using legitimate and simulated phishing emails.
- Identify and resolve potential bugs.
- Evaluate the effectiveness of the detection rules and risk scoring system.
- Complete the final project documentation.


## Developer

Nicholas Dumlao

University at Albany | CINF 505