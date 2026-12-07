# Product Growth Case Study: Retention, Engagement &amp; A/B Testing


## Business Context

Our product, Habitly, is a mobile app that helps people build and stick to daily habits. Users can create their own habits, track their progress, and see how consistently they follow their routines. The app is designed for students and young professionals interested in personal development and building healthier everyday routines.

**Business Model:**

Habitly follows a Freemium model. Users can access basic habit-tracking features for free, while premium users get unlimited habits and more advanced progress analytics.

**Product Growth Problem:**

Habitly experiences declining user engagement over time. Although users initially create habits and start tracking their progress, some gradually stop completing their daily activities and disengage from the app.

**Business Objective:**

Improve user retention by increasing consistent engagement with the app's core habit-tracking functionality.

**Research Focus:**

Identify behavioral patterns associated with higher retention and evaluate whether personalized daily reminders can improve D7 retention without negatively affecting the user experience.

## 2. Growth Model & Metric Framework

### Growth Model

Habitly's growth model is based on users developing consistent habits through repeated tracking.

**The core growth cycle:**

- **Create a habit** — users define a personal goal.
- **Track completion** — users mark their habits as completed.
- **Monitor progress** — users review their progress and streaks.
- **Build consistency** — users develop a regular habit of tracking their progress.

The assumption is that consistent engagement with the core product functionality contributes to long-term retention.

### Core Action & Retention

**Core Action:** Completing and tracking a scheduled habit.

This action represents the primary value users receive from Habitly.

Retention is measured by whether users return and continue performing this core action over time, rather than simply opening the application.

### Metric Framework

| Metric | Definition |
|:---|:---|
| **North Star Metric: Weekly Active Habit Trackers (WAHT)** | Number of unique users who complete at least one habit per week. |
| **D1 Retention** | Percentage of users who return and complete a habit one day after their initial activity. |
| **D7 Retention** | Percentage of users who return and complete a habit seven days after their initial activity. |
| **D30 Retention** | Percentage of users who return and complete a habit thirty days after their initial activity. |

Retention will also be analyzed through cohorts to identify changes in user behavior over time.

### Experiment Metrics

The experiment aims to determine whether personalized daily reminders improve D7 retention by encouraging users to return to the app and continue tracking their habits.

**Success Metric**

- **D7 Retention:** Percentage of users who return and complete at least one habit on day seven after their initial activity.

**Guardrail Metrics**

- **Notification Opt-out Rate:** Percentage of users who disable push notifications after receiving reminders.
- **App Uninstall Rate:** Percentage of users who uninstall the application during the experiment.
- **D1 Retention:** Percentage of users who return and complete at least one habit on day one after their initial activity.

The experiment will be considered successful if D7 Retention improves without negatively affecting the guardrail metrics.


## 3. Data Generation & Preparation


## 3. Data Generation & Preparation

### 3.1. Dataset Design

Since real product data is unavailable, a synthetic dataset will be generated using Python to simulate user behavior in Habitly.

The dataset will consist of four interconnected tables: `users`, `habits`, `events`, and `experiment_assignments`.

Each table represents a different aspect of user behavior and product activity.

#### 1. Users

Contains user-level information. Each row represents one unique user.

| Column | Description |
|:---|:---|
| `user_id` | Unique user identifier |
| `signup_date` | User registration date (Day 0) |
| `platform` | Operating system (iOS / Android) |
| `acquisition_channel` | User acquisition source |
| `country` | User's country |
| `push_enabled` | Whether push notifications are enabled at signup |
| `is_premium` | Whether the user has a Premium subscription |
| `premium_date` | Date of Premium subscription activation |

#### 2. Habits

Contains information about habits created by users. Each row represents one habit.

| Column | Description |
|:---|:---|
| `habit_id` | Unique habit identifier |
| `user_id` | ID of the user who created the habit |
| `created_at` | Habit creation timestamp |
| `category` | Habit category |
| `scheduled_time` | Scheduled time for habit completion |
| `frequency` | Habit frequency |

#### 3. Events

Contains user activity records. Each row represents one event in the application.

| Column | Description |
|:---|:---|
| `event_id` | Unique event identifier |
| `user_id` | ID of the user who performed the event |
| `event_time` | Event timestamp |
| `event_type` | Type of user activity |
| `habit_id` | Related habit identifier, if applicable |

**Event types:**

| Event | Description |
|:---|:---|
| `app_open` | User opened the application |
| `habit_created` | User created a habit |
| `habit_completed` | User marked a habit as completed |
| `notification_sent` | Push notification was sent |
| `notification_opened` | User opened a notification |
| `push_opt_out` | User disabled push notifications |
| `app_uninstall` | User uninstalled the application |

#### 4. Experiment Assignments

Contains information about users assigned to the A/B test. Each row represents one experiment assignment.

| Column | Description |
|:---|:---|
| `assignment_id` | Unique assignment identifier |
| `user_id` | Assigned user identifier |
| `experiment_name` | Name of the experiment |
| `experiment_group` | Assigned group (Control / Personalized) |
| `assigned_at` | Assignment timestamp |

### 3.2. Dataset Purpose

The generated dataset will be used for:

- **Retention Analysis:** Calculate D1, D7, and D30 retention.
- **Cohort Analysis:** Compare retention across user cohorts.
- **Engagement Analysis:** Examine habit creation, completion frequency, and user activity patterns.
- **Notification Analysis:** Evaluate notification delivery, engagement, and opt-out behavior.
- **A/B Testing:** Compare D7 retention between control and personalized reminder groups.


## 4. Exploratory Data Analysis

## 5. Retention & Engagement Analysis

## 6. Key Findings & Growth Opportunities

## 7. Hypothesis Prioritization

## 8. A/B Experiment Design

## 9. A/B Test Results & Statistical Analysis

## 10. Product Recommendations

## 11. Conclusion
