# Period Tracker 🩷

A simple Python-based Period Tracker application developed as a student project. 
The application allows users to log their last menstrual period, estimate the 
next expected period, and perform a basic check when a period appears to be delayed.

## Features

- 📅 Log the start date of the last period
- 🔄 Save period data for future use
- 📊 Calculate days since the last period
- 🗓️ Estimate the next expected period using a 28-day cycle
- ⚠️ Detect when a period is delayed beyond the defined buffer
- 📝 Ask basic questions about possible lifestyle-related factors
- 💬 Provide a simple result based on the user's responses
- ❗ Includes a healthcare disclaimer for missed-period results

## Technologies Used

- Python
- Tkinter – Graphical User Interface
- datetime – Date and cycle calculations
- File Handling – Persistent storage
- os – File management

## How It Works

1. The user enters the start date of their last period.
2. The application stores the date locally.
3. The application calculates the number of days since the last period.
4. Based on a default 28-day cycle, it estimates the next expected period.
5. If the period is delayed beyond the defined 7-day buffer, the application asks a series of questions.
6. Based on the responses, it displays possible contributing factors and recommends consulting a healthcare professional.

## Disclaimer

This application is developed for educational purposes only. 
It does not provide medical diagnosis or replace professional medical advice.

## Future Improvements

- Support customizable cycle lengths
- Add menstrual cycle history
- Add symptom tracking
- 
- Improve prediction using multiple previous cycles
- Add data visualization
- Develop a mobile-friendly version
- Improve privacy and secure data storage

## Author

Developed as an undergraduate Python project.
