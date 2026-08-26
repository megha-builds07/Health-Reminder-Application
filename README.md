# Health Reminder Application

A Python-based desktop health reminder application designed to help users manage daily health-related tasks through timely reminders, voice input, and voice notifications.

## About the Project

The Health Reminder Application provides an easy-to-use graphical interface where users can create an account, log in, set health reminders, and receive notifications at scheduled times.

The application also includes voice input and text-to-speech features to make the reminder system more accessible and convenient.

## Features

* User Registration and Login
* Add health reminders with a specific time
* Automatic reminder notifications
* Voice input for entering reminder tasks
* Voice input for entering reminder time
* Text-to-speech voice notifications
* Mark reminders as Taken
* Snooze reminders for 5 minutes
* Delete reminders
* Search reminders
* View reminder history
* Weekly reminder report
* Completion rate calculation
* Increase font size
* High contrast mode
* Voice speed adjustment
* Logout functionality
* User-specific reminder storage

## Technologies Used

* Python
* Tkinter – Graphical User Interface
* SpeechRecognition – Voice input
* pyttsx3 – Text-to-speech
* JSON – User and reminder data storage
* datetime – Time and date handling
* threading – Background reminder checking

## How It Works

1. The user creates an account using a username and password.
2. The user logs into the application.
3. The dashboard allows the user to enter a health-related task and set a time.
4. The reminder is stored with a `Pending` status.
5. The application continuously checks the current time.
6. When the scheduled time is reached, a notification is displayed and the application provides a voice alert.
7. The user can mark the reminder as Taken, snooze it, or delete it.
8. Users can view their reminder history and weekly completion report.

## Voice Features

The application supports voice input for both the reminder task and reminder time.

The text-to-speech system also announces reminders when their scheduled time is reached.

## Accessibility Features

The application includes features designed to improve accessibility:

* Font size adjustment
* High contrast mode
* Voice input
* Text-to-speech notifications
* Adjustable voice speed

## Data Storage

User information is stored in `users.json`.

Reminder information is stored separately for each user using a user-specific JSON file.

Example:

```text
users.json
username_reminders.json
```

## Project Structure

```text
Health-Reminder-Application/
│
├── health_reminder.py
├── README.md
├── users.json
└── username_reminders.json
```

## Requirements

Install the required Python libraries before running the application:

```bash
pip install SpeechRecognition pyttsx3
```

The application also requires microphone access for the voice-input features.

## Running the Application

Run the following command in the project directory:

```bash
python health_reminder.py
```

The application will open with the Sign Up screen.

## Future Enhancements

* Add a database such as MySQL or MongoDB
* Add mobile application support
* Add email or SMS notifications
* Add recurring reminders
* Improve voice time recognition
* Add graphical charts for weekly reports
* Add password encryption for better security

## Author

**Megha**

BCA Student
JSS Science and Technology University, Mysuru

## Project Purpose

This project was developed as a Python-based application to demonstrate GUI development, file handling, voice recognition, text-to-speech, user authentication, reminder management, and accessibility features.
