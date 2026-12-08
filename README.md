# Product Growth Case Study: Retention, Engagement &amp; A/B Testing


## 1. Business Context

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

### Data Generation

Synthetic data was generated using Python to simulate user behavior in Habitly and evaluate the impact of personalized daily reminders on retention.

The dataset contains **6,000 new users** who meet the following eligibility criteria:

- Registered between **September 1 and September 14, 2026**.
- Created at least one habit within 24 hours of signup.
- Had push notifications enabled at the time of randomization.

Users were randomly assigned to two groups with an equal split:

- **Control Group (3,000 users):** Receives standard daily reminders.
- **Treatment Group (3,000 users):** Receives personalized daily reminders.

### Experiment Duration

Each user is observed individually for 30 days, starting from their first habit completion (Day 0).

Daily reminders are sent from Day 1 through Day 30, unless the user disables notifications or uninstalls the app.

Each user has **31 daily activity records**, covering Day 0 through Day 30 inclusive. The observation period after Day 0 is 30 days.

Since users can create their first habit within 24 hours of signup, the final Day 0 may fall after September 14, depending on when the user completes their first habit.

### Dataset Structure

Three datasets were generated:

| Dataset | Records | Description |
|:---|---:|:---|
| `users.csv` | 6,000 | User profiles, signup dates, first habit creation, experiment groups and user attributes. |
| `daily_activity.csv` | 186,000 | Daily user activity from Day 0 to Day 30, including app opens, habit completions and progress views. |
| `user_events.csv` | 170,894 | Event log containing reminder deliveries, notification interactions, notification opt-outs and app uninstalls. |

The datasets will be used for behavioral analysis, cohort analysis, retention measurement and A/B test evaluation.



## 4. Exploratory Data Analysis

## 5. Retention & Engagement Analysis

## 6. Key Findings & Growth Opportunities

## 7. Hypothesis Prioritization

## 8. A/B Experiment Design

## 9. A/B Test Results & Statistical Analysis

## 10. Product Recommendations

## 11. Conclusion
