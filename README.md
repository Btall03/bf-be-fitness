# BF — BE FITNESS
#### Video Demo: https://youtu.be/zwQEkbcxEs0
#### Description:

**BF — BE FITNESS** is a comprehensive, dark-themed full-stack fitness tracking web application designed to help users take control of their physical transformation, set clear fitness goals, log daily workouts, and visually document their body progress over time. Built as my final project for CS50x, the application combines a clean, modern, and responsive user interface with a robust relational database backend to deliver an intuitive and motivating fitness management experience.

### Project Overview and Motivation
Many fitness tracking tools are either overly cluttered with complex metrics or lack a dedicated way to visually compare physical transformation alongside workout consistency. **BF — BE FITNESS** solves this problem by bringing goal setting, workout logging, and body progress photography together into a single, streamlined dashboard. Inspired by minimalist dark-mode athletic interfaces, the application focuses on clarity, speed, and personal accountability.

### Key Features
1. **User Authentication & Profile Management:** Secure registration, login, and session management ensuring that each user's fitness logs, goals, and progress photos remain private and personalized.
2. **Goal Setting & Tracking:** Users can define specific fitness objectives—such as target weight, muscle gain, fat loss, or workout frequency—and monitor their milestone progress directly from the main dashboard.
3. **Workout Logging System:** A structured workout tracker that allows users to record exercise sessions, sets, repetitions, weights, and workout notes, making it easy to review past performance and maintain progressive overload.
4. **Body Photography & Check-In Tracker:** A dedicated visual check-in module where users can upload and organize progress photos by date, enabling side-by-side visual comparisons of their transformation journey.
5. **Responsive Dark UI:** Designed with a sleek black and high-contrast aesthetic that looks great on both desktop and mobile browsers, ensuring effortless logging whether at home or in the gym.

### Technical Architecture & File Structure
- **`app.py`:** The core backend application built with Python and Flask. It handles all HTTP routing, user authentication, form validation, file uploads for body check-in photos, session security, and database queries.
- **`fitness.db` (SQLite Database):** Stores all persistent application data across normalized relational tables, including user accounts (with hashed passwords), fitness goals, workout history entries, and metadata/paths for uploaded progress images.
- **`templates/` Directory:** Contains all Jinja2 HTML templates (`layout.html`, `index.html`, `login.html`, `register.html`, `workouts.html`, `goals.html`, `progress.html`) structured for dynamic rendering and clean template inheritance.
- **`static/` Directory:** Houses custom CSS stylesheets responsible for the signature dark theme, responsive layout adjustments, client-side JavaScript for interactive UI elements, and secure storage for user-uploaded check-in imagery.
- **`requirements.txt`:** Lists all Python dependencies (such as Flask and Werkzeug) required to run the application smoothly in any environment.

### Design Choices & Future Improvements
During development, SQLite was chosen for its lightweight reliability and seamless integration with Python and Flask, while Bootstrap 5 paired with custom CSS ensured rapid, mobile-friendly styling without sacrificing the custom dark aesthetic. In future updates, I plan to add interactive progress charts for weight and strength trends, customizable workout templates, and automated weekly summary reports.
