
# Phishing Email Detector - User Guide


## 1. Introduction

The Phishing Email Detector is an educational cybersecurity
application that helps users recognize potential phishing
indicators within emails. The application analyzes email
content and provides a risk score, risk classification,
detailed findings, and security recommendations.

No cybersecurity or programming experience is required
to use the graphical interface once it has been set up.


## 2. System Requirements

Before running the application, users should have:

- Python 3 installed
- Tkinter available
- A copy of the project files
- A computer capable of running Python

The application was developed and tested on macOS.
Compatibility with other operating systems has not
been verified.


## 3. Launching the Application

1. Open a terminal or command prompt.
2. Navigate to the Phishing-Email-Detector folder.
3. Enter the following command:

       python3 phishing_gui.py

4. The Phishing Email Detector window should appear.


## 4. Understanding the Interface

![Application Interface](application_preview.png)

The application contains the following components:

| Component | Description |
|-----------|-------------|
| Email Input Box | Area where users paste email content |
| Analyze Email | Begins the phishing detection process |
| Clear | Removes email content and previous results |
| Phishing Risk Score | Displays the total calculated score |
| Risk Classification | Displays Low, Medium, or High Risk |
| Analysis Results | Displays detected phishing indicators |
| Security Recommendation | Provides suggested safety precautions |
| Status Message | Displays confirmation or error messages |


## 5. Analyzing an Email

1. Open the email you would like to examine.
2. Copy the email's text without opening suspicious links
   or attachments.
3. Paste the copied content into the email input box.
4. Click the Analyze Email button.
5. Review the risk score and risk classification.
6. Read the detailed findings and security recommendation.
7. Click Clear before analyzing another email.

Users may also use Command + Enter on macOS or
Control + Enter while inside the email input box
to begin an analysis.


## 6. Understanding the Results

### Low Risk (0-2 Points)

Few or no phishing indicators were detected. Users should
still remain cautious because the absence of suspicious
indicators does not guarantee that an email is safe.

### Medium Risk (3-6 Points)

Potential phishing indicators were detected. Users should
verify the sender through a trusted communication channel
before interacting with links or providing information.

### High Risk (7 or More Points)

Significant phishing indicators were detected. Users should
avoid clicking links, downloading attachments, or providing
personal information until the email has been verified.
Suspicious emails may also be reported to the appropriate
IT or security department.


## 7. Example Analysis

### Sample Email

(COPY)

URGENT! Click here to verify your password at
http://192.0.2.10/verify-password

### Expected Results

| Detected Indicator | Points |
|--------------------|--------|
| Urgent | 1 |
| Click here | 1 |
| Verify your password | 3 |
| Uses HTTP instead of HTTPS | 2 |
| Uses an IP address | 2 |
| URL contains "verify" | 2 |
| URL contains "password" | 2 |
| Total Risk Score | 13 |

Risk Classification: High Risk

The application recommends avoiding suspicious links,
attachments, and requests for personal information.

This example is simulated and is intended for educational
purposes. Users should not visit the sample URL.


## 8. Troubleshooting

### Application Does Not Open

Verify that Python 3 is installed by entering:

    python3 --version

Verify that Tkinter is available by entering:

    python3 -m tkinter

### File Not Found

Make sure the terminal is located inside the project folder
and that phishing_gui.py and phishing_detector.py are
both present.

### Empty Input Error

The application requires email content before an analysis
can be performed. Paste an email into the input box and
try again.

### Unexpected Risk Classification

The application relies on predefined detection rules.
Legitimate emails may contain suspicious phrases, while
phishing emails may avoid the indicators being examined.

An unexpected classification does not necessarily indicate
a software malfunction.


## 9. Privacy and Security

Email content is analyzed locally on the user's computer.
The application does not transmit email content to external
services or visit URLs contained within the email.

Users should avoid entering unnecessary personal or
confidential information and follow their organization's
information security policies.


## 10. Application Limitations

- The application cannot fully understand email context.
- Sender identities and email headers are not verified.
- Attachments are not analyzed.
- Website destinations and domain reputation are not verified.
- False positives and false negatives may occur.
- Risk scores do not represent statistical probabilities.

The application should be used as an additional educational
resource rather than the sole method of determining whether
an email is malicious.


## 11. Developer Information

Nicholas Dumlao
University at Albany
Master's in Cybersecurity and Risk - Policy and Health Information
CINF 505 - Software Engineering
Prof. Siyuan Cheng

GitHub Repository:
https://github.com/CookiMoxter/Phishing-Email-Detector
