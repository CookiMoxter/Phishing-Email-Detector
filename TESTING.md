
# Phishing Email Detector - Software Testing

## Testing Purpose

The purpose of this testing phase is to evaluate the functionality,
reliability, and usability of the Phishing Email Detector. Testing
will help identify potential errors and limitations within the
application.


## Testing Objectives

- Verify that phishing detection functions work correctly.
- Verify that risk scores are calculated accurately.
- Evaluate risk classifications.
- Identify potential false positives and false negatives.
- Test the graphical user interface.
- Evaluate how the application handles unusual inputs.


## Testing Environment

- Operating System: macOS
- Programming Language: Python 3
- Development Environment: Visual Studio Code
- Graphical Interface: Tkinter


## Testing Results

| Test ID | Description | Expected Result | Actual Result | Status |
|---------|-------------|-----------------|---------------|--------|
| T01 | Meeting reminder | 0 points, Low Risk | 0 points, Low Risk | Pass |
| T02 | Academic announcement | 0 points, Low Risk | 0 points, Low Risk | Pass |
| T03 | Legitimate HTTPS link | 0 points, Low Risk | 0 points, Low Risk | Pass |
| T04 | Urgent workplace notification | 1 points, Low Risk | 1 points, Low Risk | Pass |
| T05 | Cybersecurity awareness announcement | 6 points, Medium Risk | 6 points, Medium Risk |Pass |
| T06 | Account suspension phishing | 7 points, High Risk | 7 points, High Risk | Pass |
| T07 | Financial information phishing | 9 points, High Risk | 9 points, High Risk | Pass |
| T08 | Suspicious URL phishing | 8 points, High Risk | 8 points, High Risk | Pass |
| T09 | Shortened URL phishing | 4 points, Medium Risk | 4 points, Medium Risk | Pass |
| T10 | Subtle phishing attempt | 0 points, Low Risk | 0 points, Low Risk | Pass |
| T11 | Empty input | Error message, no score | Error message, no score | Pass |
| T12 | Whitespace input | Error message, no score | Error message, no score | Pass |
| T13 | Mixed capitalization | 5 points, Medium Risk | 5 points, Medium Risk | Pass |
| T14 | Repeated suspicious keywords | 1 point, Low Risk | 1 point, Low Risk | Pass |
| T15 | Malformed URL | 2 points, Low Risk | 2 points, Low Risk | Pass |
| T16 | Special characters and numbers | 0 points, Low Risk | 0 points, Low Risk | Pass |
| T17 | Multiple URLs | 8 points, High Risk | 8 points, High Risk | Pass |
| T18 | Clear button after analysis | All fields reset | All fields reset | Pass |
| T19 | Consecutive email analyses | Previous results replaced | Previous results replaced | Pass |
| T20 | Large email input | 0 points, Low Risk; no crash | 0 points, Low Risk; no crash | Pass |
| T21 | Missing domain name | 2 points, Low Risk | 2 points, Low Risk | Pass |
| T22 | Shortened URL subdomain | 2 points, Low Risk | 2 points, Low Risk | Pass |
| T23 | Similar domain name | 0 points, Low Risk | 0 points, Low Risk | Pass |
| T24 | Keyboard shortcut | Analysis without extra blank line | Analysis without extra blank line | Pass |


## Performance Evaluation

A total of 20 functional tests were conducted, including
legitimate emails, simulated phishing emails, and unusual
inputs. All 20 tests matched their expected functional results.

Ten email samples were used to evaluate classification
performance. Medium and High Risk classifications were treated
as positive phishing alerts, while Low Risk classifications
were treated as negative results.

### Confusion Matrix

| Actual Email Type | Phishing Alert | Low Risk |
|-------------------|----------------|----------|
| Phishing          | 4              | 1        |
| Legitimate        | 1              | 4        |

### Performance Metrics

| Metric | Result |
|--------|--------|
| Accuracy | 80% |
| Precision | 80% |
| Recall | 80% |
| F1 Score | 80% |
| Specificity | 80% |
| False Positive Rate | 20% |
| False Negative Rate | 20% |


## Identified Issues

### False Positive (T05)

A legitimate cybersecurity awareness email was classified
as Medium Risk because it contained phrases associated with
sensitive information. The application was unable to
understand that the email was warning users against sharing
this information rather than requesting it.

### False Negative (T10)

A simulated phishing email was classified as Low Risk
because it did not contain any predefined suspicious
keywords, sensitive information requests, or suspicious
URL characteristics.


## Reliability Improvements

Following the initial testing phase, several improvements
were implemented to strengthen the reliability and usability
of the application.

### URL Validation

Additional validation was implemented to identify URLs that
do not contain a valid hostname.

### Shortened URL Detection

The URL detection function was expanded to recognize
subdomains associated with known URL shortening services
while avoiding unrelated domains with similar names.

### Keyboard Shortcut Compatibility

The keyboard shortcut functionality was improved to support
operating system differences and prevent unnecessary blank
lines from being inserted into the email input box.

### Regression Testing

After implementing these improvements, the original 20
functional tests were repeated to ensure that the changes
did not negatively affect existing functionality. All
original tests and four additional tests passed.


## Testing Conclusion

A total of 24 functional test cases were conducted throughout
the development of the Phishing Email Detector. All 24 tests
passed successfully, demonstrating that the application
performed according to its intended functionality.

The classification evaluation achieved an accuracy,
precision, recall, and F1 score of 80% across ten synthetic
email samples. One false positive and one false negative
were identified due to the limitations of rule-based
detection.

Following the initial testing phase, improvements were made
to URL validation, shortened URL detection, and keyboard
shortcut functionality. Regression testing was conducted
to ensure that these improvements did not interfere with
existing features.

Overall, the application provides a useful way for users
to identify potential phishing indicators. However, it
should not be considered a replacement for professional
email security solutions. Future improvements could include
contextual analysis, additional detection rules, sender
verification, and testing with a larger dataset.