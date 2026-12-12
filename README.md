# Phishing-Email-Detector

## Project Description

The program would let a user enter or paste an email and scan it for common signs of phishing. It could check for suspicious links, urgent language, requests for personal information, unusual wording, and other warning signs.

The goal of this project is to develop a risk scoring system that classifies emails as Low, Medium, or High Risk and provides explanations for the warning signs detected. I also plan to develop a graphical user interface to make the application easier to use for individuals who may not have advanced cybersecurity knowledge.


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


## Technologies and Tools

- Python: Main programming language used to develop the application.
- Regular Expressions(re): Planned for identifying patterns and extracting URLs.
- urllib.parse: Planned for examining suspicious links.
- Tkinter: Planned for developing a graphical user interface.
- Visual Studio Code: Code editor used for development and testing.
- Git and GitHub: Used for version control and tracking project progress.


## Current Project Status

The project is currently under development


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


### Planned Features

- Graphical user interface
- Testing and debugging


## Developer

Nicholas Dumlao

University at Albany | CINF 505