
# CS 361 Software Engineering 1 Term Project:<br>Habit Tracker

## Table of contents

1. [Assignment Description](https://github.com/CS361-2025-Winter-Term/Kitab/blob/main/README.md#assignment-description)
2. [Authors](https://github.com/CS361-2025-Winter-Term/Kitab/blob/main/README.md#authors) 
3. [Requirement Specification](https://github.com/CS361-2025-Winter-Term/Kitab/blob/main/README.md#requirement-specification)
4. [Design](https://github.com/CS361-2025-Winter-Term/Kitab/blob/main/README.md#design)
5. [Implementation](https://github.com/CS361-2025-Winter-Term/Kitab/blob/main/README.md#implementation)
6. [Tests](https://github.com/CS361-2025-Winter-Term/Kitab/blob/main/README.md#tests)
7. [Verify/Validate](https://github.com/CS361-2025-Winter-Term/Kitab/blob/main/README.md#verifyvalidate)
8. [Meeting Requirements](https://github.com/CS361-2025-Winter-Term/Kitab/blob/main/README.md#meeting-requirements)

## Assignment Description

<a href="https://canvas.oregonstate.edu/courses/2013153/pages/week-2-2025-winter-term-course-project-description?module_item_id=25151855">From Dr. Raffaele de Amicis's "Week 2 - 2025- Winter Term - Course Project Description'</a>

> **Purpose and Rationale**
>
> In today's fast-paced world, maintaining personal well-being and developing positive habits are increasingly challenging. People often struggle to balance their daily responsibilities with the pursuit of healthier, more productive lifestyles. Recognizing this common
> struggle, the "Personal Habit Tracking Application" project is being undertaken with a clear and compelling purpose: to provide individuals with a digital tool that simplifies the process of habit formation and maintenance.
> <br>The application aims to address the following key needs:
>
> - **Facilitating Habit Formation**: The app is designed to help users establish and stick to beneficial habits by providing a structured and user-friendly platform for tracking daily activities.<br>
> - **Enhancing Personal Accountability**: By allowing users to set goals, monitor progress, and receive reminders, the application enhances personal accountability, a crucial element in habit formation.<br>
> - **Providing Insightful Feedback**: The app will offer visual progress tracking and insightful feedback, enabling users to understand their patterns, celebrate achievements, and identify areas for improvement.<br>
> - **Encouraging Consistency**: Habit formation relies heavily on consistency. The application's reminder system and streak-tracking features are geared towards encouraging regular engagement with desired habits.<br>
> - **Leveraging Technology for Well-being**: In an era where technology often contributes to lifestyle challenges, this project aims to use technology as a positive force, aiding users in achieving personal growth and well-being.<br>
> - **The "Personal Habit Tracking Application**" is more than just a tool; it's a companion in the journey towards a healthier, more organized, and fulfilling life. Through this project, we aim to empower individuals to take control of their daily habits, making
> positive lifestyle changes that are both achievable and sustainable.

> **Usage Scenario: "Emma's Journey to Building Healthy Habits"**
>
> This scenario illustrates the user journey, focusing on the app's features like habit logging, reminders, progress tracking, and community engagement. It demonstrates how the application can effectively aid users in developing and maintaining healthy habits.

> **Background**
>
> Emma, a university student, struggles to maintain healthy habits amidst her busy schedule. She decides to use the Personal Habit Tracking Application to help her establish and stick to a routine of positive habits.

> **Scenarios**
>
> *Initial Setup*
>
> - Account Creation: Emma installs the application on her laptop and creates an account, entering her basic details.<br>
> - Goal Setting: She is prompted to set her initial goals. Emma chooses three habits she wants to develop:
>    - Drinking 8 glasses of water daily.
>    - Reading for 30 minutes before bed.
>    - Jogging for 20 minutes every morning.
> - Habit Customization: For each habit, Emma sets specific parameters:
>    - For water intake, she opts for reminders every 2 hours.
>    - For reading, she sets a reminder for 9:30 PM daily.
>    - For jogging, she chooses a morning reminder at 7:00 AM.
>
> *Daily Use*
>
> - Habit Logging: Each day, Emma logs her activities:
>    - She ticks off a glass of water after each intake.
>    - She starts a timer within the app when she begins reading.
>    - She records her jogging time and distance.
> - Notifications and Reminders: The app sends Emma timely reminders. If she misses a habit, the app asks if she wants to reschedule or skip for the day.
> - Progress Tracking: The app provides a visual representation of her weekly and monthly progress. It shows her current streaks and congratulates her on milestones achieved.
>
> *Review and Adaptation*
>
> - Habit Review: At the end of each month, the app presents a detailed report of Emma's progress, highlighting her most consistent habits and areas needing improvement.
> - Goal Adjustment: Based on her progress, Emma feels motivated to add a new habit – meditating for 10 minutes daily. She easily adds this to her habit list and sets up reminders.
>
> *Continuous Engagement*
>
> - The application occasionally introduces challenges (like a 7-day perfect streak challenge) to keep Emma engaged.
> - It also provides educational content on the benefits of her specific habits, reinforcing her motivation.

> **Outcome**
>
> Over time, Emma successfully incorporates these habits into her daily routine. The application's tracking and reminders make the process manageable and enjoyable for her. She feels more organized, healthier, and appreciative of the positive changes brought about by
> the Personal Habit Tracking Application.


## Authors

- [Aspen Frazee](https://github.com/evilfrogking)
- [Samuel Garcia-Lopez](https://github.com/MariMari01)
- [Natalia Zaitseva](https://github.com/natashazai)
- [Max Baker](https://github.com/Crimson-Ender)
- [Ethan Jones](https://github.com/LaserBread)
- [Arstanbek Bulanbekov](https://github.com/Auremis)
- [Zahra Alsulaimawi](https://github.com/QuiteRocks)
- [Haddy Alnasser](https://github.com/HaddyEmerald)

## Requirement Specification
See: <a href="https://github.com/orgs/CS361-2025-Winter-Term/projects/17/views/9">CS361-2025-Winter-Term Project - Kitab</a> for a more detailed layout of the project requirements.

> ### 1. User Profile Creation and Management
> 
> - **Features**:
>    - Allow users to create, edit, delete, and view profiles.
>    - Include fields: username, password, email, and notification preferences.
> - **Validation Rules**:
>    - Username:
>        - 4-16 characters, Latin letters [a-Z], digits [0-9], and symbols [- _].
>        - It must be unique across all users.
>    - Password:
>        - 8-24 characters with at least:
>            - 1 uppercase letter,
>            - 1 lowercase letter, 3 digits, and 1 special character [!@#$%^&*()-_=+].
>        - Plain text storage is prohibited.
>            - Store passwords securely (for example: by using bcrypt hashingLinks to an external site.).
> - **Persistence**:
>     - Store user profiles in a database or file for access across restarts.
> - **Authentication**:
>     - Require username and password for login.
>     - Lock user accounts after 5 failed login attempts within 10 minutes (prevent brute force attacks).

> ### 2. Habit Cataloging and Customization
> 
> - **Features**:
>     - Users can create, edit, delete, and view habits.
>     - Habit Creation:
>         - Provide templates for common habits (e.g., hydration, exercise, reading).
>         - Allow custom habits with unique names, flexible frequency, reminders, and an optional end date.
>     - Habit Parameters:
>         - Frequency: Daily, weekly, monthly, multiple times per day, or specific days of the week.
>         - End Date: Minimum 2 days after the current date.
>         - Reminder Settings: Up to 3 reminders per occurrence.
>         - Memorize the creation date and time.
> - **Validation Rules**:
>    - Habit names: Latin letters [a-Z] and spaces. It must be unique per user.
> - **Persistence**:
>    - Store habits bound to user accounts persistently.
>    - Ensure habits are not accessible by other profiles.

> ### 3. Reminder and Notification System
> 
> - **Customizable Reminders**:
>    - Allow users to set up to 3 reminders for each habit occurrence.
>    - Notifications should include a random motivational message from a predefined list of at least 10 messages.
> - **Notification Types**:
>    - Reminders for upcoming habits.
>    - Alerts for missed habits with rescheduling options.
> - **Technical Details**:
>    - Notifications must be tied to user profiles.
>    - Additional Enhancements: Use OS-level APIs to send notifications even when the app is closed.

> ### 4. Streak Tracking and Visualization
> 
> - **Features**:
>    - Track and display streaks for each habit.
>    - Record streak history, including interrupted streaks with dates.
>    - Visualize streaks using:
>        - Weekly and monthly progress graphs.
>        - Heatmaps for identifying habit patterns.
> - **Persistence**:
>    - Save streak data persistently and associate it with individual profiles.

> ### 5. Goal Setting and Tracking
> 
> - **Goal Types**:
>    - Streak count goals (e.g., complete a habit 3 times in a row).
>    - Completion count goals within a time frame (e.g., complete 5 times in a month).
>    - Streak duration goals within a time frame (e.g., maintain a streak for 3 weeks).
> - **Features**:
>    - Maximum of 3 active goals per habit.
>    - Goals can be canceled or modified.
>    - Maintain a history of completed and failed goals.
> - **Progress Tracking**:
>    - Track and visualize daily, weekly, and monthly progress.
> - **Persistence**:
>    - Store all goal-related data persistently and tie it to user profiles.

> ### 6. Gamification Elements
> 
> - **Features**:
>    - Achievements:
>        - At least 5 predefined achievements with varying difficulty (e.g., maintain a habit streak for 2 weeks).
>    - Challenges:
>        - Weekly random challenges for specific habits (e.g., "Keep this habit on a streak for 7 days").
>    - Profile Levels:
>        - Gain XP for completed challenges (150 XP) and achievements (100–1500 XP).
>        - Level up every 1000 XP.
>    - Leaderboard:
>        - Display profiles on the same device, sorted by level and completed achievements.
> - **Persistence**:
>    - Store gamification data for each profile persistently.

> ### 7. Export and Import of User Data
> 
> - **Features**:
>    - Export:
>       - Save all user-related data (profile, goals, streaks, reminders, etc.) into an encrypted file.
>    - Import:
>       - Validate and recreate profiles from exported files.
>    - Security:
>       - Encrypt exported data, accessible only with the correct username and password.
>       - Notify users of any validation errors during import.
>    - Scope:
>       - Export and import only apply to the current user profile.

> ### 8. Data Analysis and Insightful Feedback
> 
> - **Features**:
>    - Analyze user performance to:
>       - Highlight completion rates (e.g., percentage of days a habit was completed).
>       - Identify habits with the highest and lowest completion rates.
>       - Suggest optimal times for habit completion based on historical data.
>       - Recommend adjustments to goals or frequency based on trends.
>    - Visualize insights using:
>       - Charts for streak and completion trends.
>       - Heatmaps for time-of-day performance.
>       - Cross-habit correlations.
> - **Persistence**:
>    - Store analytics data persistently and link it to individual profiles.

> ### 9. Sharing Habit and Goal Progress
> 
> - **Features**:
>    - Share progress with other users on the same device, including streak counts, goal completions, and achievements.
>    - Customizable sharing options (e.g., share only streaks, exclude goals).
>    - Notify recipients of shared milestones in a news summary shown upon app start.
> - **User Consent**:
>    - Users must explicitly enable and can revoke sharing at any time.
> - **Persistence**:
>    - Store shared data securely and associate it with the relevant profiles.

> ### Notes:
> 
> - **Error Handling**:
>    - Provide clear error messages for validation failures (e.g., invalid usernames, incomplete habit settings).


## Design

## Implementation

## Tests

## Verify/Validate

## Meeting Requirements
