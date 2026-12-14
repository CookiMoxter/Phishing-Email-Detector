# Phishing Email Detector - Graphical User Interface
# Developer: Nicholas Dumlao
# Course: CINF 505 - Software Engineering
# University at Albany
# Description: Provides a graphical interface for phishing email analysis

# Imports - Tkinter, ScrolledText and detection functions
import tkinter as tk

from tkinter.scrolledtext import ScrolledText

from phishing_detector import (
    detect_keywords,
    detect_sensitive_info,
    detect_suspicious_urls,
    calculate_risk_score,
    classify_risk,
    get_recommendation
)

# Performs analysis and displays results
def analyze_email():
    email = email_input.get("1.0", tk.END).strip()

    if email == "":
        reset_results()
        status_label.config(
            text="Please enter email content before analyzing.",
            fg="#DC2626"
        )
        return

    detected_keywords = detect_keywords(email)

    detected_sensitive_info = detect_sensitive_info(email)

    suspicious_urls = detect_suspicious_urls(email)

    risk_score = calculate_risk_score(
        detected_keywords,
        detected_sensitive_info,
        suspicious_urls
    )

    risk_level = classify_risk(risk_score)

    recommendation = get_recommendation(risk_level)

    score_label.config(text=f"{risk_score} points")

    if risk_level == "Low Risk":
        risk_color = "#15803D"
    elif risk_level == "Medium Risk":
        risk_color = "#B45309"
    else:
        risk_color = "#DC2626"

    risk_label.config(
        text=risk_level,
        fg=risk_color
    )

    # Detailed analysis results
    results_output.config(state=tk.NORMAL)
    results_output.delete("1.0", tk.END)

    results_output.insert(
        tk.END, "SUSPICIOUS KEYWORDS\n", "heading"
    )

    if detected_keywords:
        for keyword in detected_keywords:
            results_output.insert(tk.END, f"- {keyword}\n")
    else:
        results_output.insert(tk.END, "None detected.\n")

    results_output.insert(
        tk.END, "\nSENSITIVE INFORMATION REQUESTS\n", "heading"
    )

    if detected_sensitive_info:
        for item in detected_sensitive_info:
            results_output.insert(tk.END, f"- {item}\n")
    else:
        results_output.insert(tk.END, "None detected.\n")

    results_output.insert(
        tk.END, "\nSUSPICIOUS URLs\n", "heading"
    )

    if suspicious_urls:
        for url, reasons in suspicious_urls:
            results_output.insert(tk.END, f"{url}\n")

            for reason in reasons:
                results_output.insert(tk.END, f"  - {reason}\n")
    else:
        results_output.insert(tk.END, "None detected.\n")

    results_output.insert(
        tk.END, "\nSECURITY RECOMMENDATION\n", "heading"
    )

    results_output.insert(tk.END, recommendation)

    results_output.config(state=tk.DISABLED)

    status_label.config(
        text="Analysis completed successfully.",
        fg="#15803D"
    )

# Resets the results section
def reset_results():
    score_label.config(text="--")

    risk_label.config(
        text="Not Analyzed",
        fg="#64748B"
    )

    results_output.config(state=tk.NORMAL)
    results_output.delete("1.0", tk.END)
    results_output.config(state=tk.DISABLED)

# Clears email content and results
def clear_email():
    email_input.delete("1.0", tk.END)
    status_label.config(text="")
    reset_results()
    email_input.focus_set()

# Configure the main application window
window = tk.Tk()

window.title("Phishing Email Detector")
window.geometry("850x800")
window.minsize(650, 700)
window.configure(bg="#F1F5F9")

# Application header
header_frame = tk.Frame(
    window,
    bg="#10243A"
)

header_frame.pack(fill="x")

title_label = tk.Label(
    header_frame,
    text="Phishing Email Detector",
    font=("Arial", 26, "bold"),
    bg="#10243A",
    fg="#FFFFFF"
)

title_label.pack(pady=(20, 5))

subtitle_label = tk.Label(
    header_frame,
    text="Identify potential phishing indicators in your emails.",
    font=("Arial", 13),
    bg="#10243A",
    fg="#CBD5E1"
)

subtitle_label.pack(pady=(0, 20))

# Email input section
input_label = tk.Label(
    window,
    text="Enter Email Content",
    font=("Arial", 15, "bold"),
    bg="#F1F5F9",
    fg="#10243A"
)

input_label.pack(anchor="w", padx=30, pady=(10, 5))

instruction_label = tk.Label(
    window,
    text="Paste the email you would like to analyze into the box below.",
    font=("Arial", 11),
    bg="#F1F5F9",
    fg="#64748B"
)

instruction_label.pack(
    anchor="w",
    padx=30,
    pady=(0, 8)
)

email_input = ScrolledText(
    window,
    height=6,
    font=("Arial", 13),
    bg="#FFFFFF",
    fg="#334155",
    insertbackground="#334155",
    wrap=tk.WORD,
    padx=10,
    pady=10
)

email_input.pack(fill="x", padx=30)

# Application buttons and shortcut instructions
button_frame = tk.Frame(
    window,
    bg="#F1F5F9"
)

button_frame.pack(fill="x", padx=30, pady=15)

analyze_button = tk.Button(
    button_frame,
    text="Analyze Email",
    font=("Arial", 13, "bold"),
    bg="#2563EB",
    fg="#10243A",
    width=15,
    command=analyze_email
)

analyze_button.pack(side="left", padx=(0, 10))

clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 13),
    bg="#E2E8F0",
    fg="#334155",
    width=10,
    command=clear_email
)

clear_button.pack(side="left")

shortcut_label = tk.Label(
    button_frame,
    text="Cmd/Ctrl + Enter to analyze",
    font=("Arial", 10),
    bg="#F1F5F9",
    fg="#64748B"
)

shortcut_label.pack(side="right")

# Application status messages
status_label = tk.Label(
    window,
    text="",
    font=("Arial", 12),
    bg="#F1F5F9",
    fg="#334155"
)

status_label.pack(anchor="w", padx=30, pady=5)

# Analysis results section
results_label = tk.Label(
    window,
    text="Analysis Results",
    font=("Arial", 18, "bold"),
    bg="#F1F5F9",
    fg="#10243A"
)

results_label.pack(anchor="w", padx=30, pady=(10, 5))

# Risk score and classification cards
risk_frame = tk.Frame(
    window,
    bg="#F1F5F9"
)

risk_frame.pack(fill="x", padx=30, pady=5)

risk_frame.columnconfigure(0, weight=1, uniform="risk")
risk_frame.columnconfigure(1, weight=1, uniform="risk")

score_card = tk.Frame(
    risk_frame,
    bg="#FFFFFF",
    highlightbackground="#CBD5E1",
    highlightthickness=1
)

score_card.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 5)
)

score_heading = tk.Label(
    score_card,
    text="PHISHING RISK SCORE",
    font=("Arial", 11),
    bg="#FFFFFF",
    fg="#64748B"
)

score_heading.pack(pady=(10, 3))

score_label = tk.Label(
    score_card,
    text="--",
    font=("Arial", 24, "bold"),
    bg="#FFFFFF",
    fg="#10243A"
)

score_label.pack(pady=(0, 10))

classification_card = tk.Frame(
    risk_frame,
    bg="#FFFFFF",
    highlightbackground="#CBD5E1",
    highlightthickness=1
)

classification_card.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=(5, 0)
)

classification_heading = tk.Label(
    classification_card,
    text="RISK CLASSIFICATION",
    font=("Arial", 11),
    bg="#FFFFFF",
    fg="#64748B"
)

classification_heading.pack(pady=(10, 3))

risk_label = tk.Label(
    classification_card,
    text="Not Analyzed",
    font=("Arial", 24, "bold"),
    bg="#FFFFFF",
    fg="#64748B"
)

risk_label.pack(pady=(0, 10))

# Scrollable analysis results display
results_output = ScrolledText(
    window,
    height=10,
    font=("Arial", 12),
    bg="#FFFFFF",
    fg="#334155",
    wrap=tk.WORD,
    padx=10,
    pady=10,
    state=tk.DISABLED
)

results_output.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=(5, 10)
)

results_output.tag_configure(
    "heading",
    font=("Arial", 12, "bold"),
    foreground="#10243A"
)

# Application disclaimer
disclaimer_label = tk.Label(
    window,
    text="Analysis does not guarantee that an email is safe or malicious.",
    font=("Arial", 11),
    bg="#F1F5F9",
    fg="#64748B",
    wraplength=580
)

disclaimer_label.pack(pady=(0, 15))

# Configure keyboard shortcuts
def analyze_shortcut(event):
    analyze_email()
    return "break"

if window.tk.call("tk", "windowingsystem") == "aqua":
    email_input.bind("<Command-Return>", analyze_shortcut)

email_input.bind("<Control-Return>", analyze_shortcut)

email_input.focus_set()
# Start the graphical application
window.mainloop()
