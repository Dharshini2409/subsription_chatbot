# Subscription Tracker AI

## Overview

Subscription Tracker AI is a Streamlit-based web application that helps users manage and track their recurring subscriptions using Google's Gemini AI. The application answers questions about subscription details stored in a local knowledge base and provides expense-related insights.

## Features

* AI-powered chatbot for subscription management
* Track monthly and yearly subscriptions
* View subscription details from a knowledge base
* Calculate total subscription expenses
* Receive spending reduction suggestions
* Interactive chat interface built with Streamlit

## Technologies Used

* Python
* Streamlit
* Google Gemini API (`google-genai`)
* Session State
* Text-based Knowledge Base

## Project Structure

```text
Subscription-Tracker-AI/
│
├── app.py              # Main Streamlit application
├── database.txt        # Subscription knowledge base
├── requirements.txt    # Project dependencies
└── README.md
```

## Installation

1. Clone the repository.

```bash
git clone <repository-url>
cd Subscription-Tracker-AI
```

2. Install the required packages.

```bash
pip install -r requirements.txt
```

3. Add your Gemini API key in `app.py`.

```python
genai.Client(api_key="YOUR_API_KEY")
```

4. Update `database.txt` with your subscription information.

5. Run the application.

```bash
streamlit run app.py
```

## Usage

* Launch the application in your browser.
* Enter questions related to your subscriptions.
* The AI responds using only the information available in `database.txt`.

### Example Questions

* What subscriptions do I have?
* How much do I spend every month?
* What is my yearly subscription cost?
* Which subscriptions are billed yearly?
* Suggest ways to reduce my subscription expenses.

## Knowledge Base

The application reads subscription information from `database.txt`. The AI only answers questions based on the contents of this file. If the requested information is unavailable, it responds:

> "Sorry, I do not have that information."

## Future Improvements

* Add new subscriptions through the web interface
* Edit or delete existing subscriptions
* Store data in a database instead of a text file
* User authentication
* Visual expense charts and analytics
* Email reminders for upcoming renewals

## License

This project is intended for educational and learning purposes.
