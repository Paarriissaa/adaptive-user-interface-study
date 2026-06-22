# Adaptive User Interface Study

This is a project that looks at how adaptive user interfaces affect people when they are trying to find information.

---

# Project Overview

The Adaptive User Interface Study is trying to figure out if adaptive assistance can help people interact with computers better than interfaces that do not change.

The system looks at two types of interfaces:

### Static Interface

This is where people do not get any help when they are doing tasks.

### Adaptive Interface

This is where people get hints that are related to how they did on tasks.

The experiment checks if adaptive support helps people do tasks better.

---

# Research Objectives

The Adaptive User Interface Study wants to know if adaptive interfaces can:

* Help people finish tasks faster

* Make people give correct answers

* Reduce the number of mistakes people make

* Help people do tasks overall

---

# Experimental Design

## Things That Are Changed

### Type of Interface

* Static interface

* Adaptive interface

### How Hard The Tasks Are

* Easy tasks

* tasks

* Hard tasks

---

## Things That Are Measured

* How long it takes to finish tasks

* How accurate the answers are

* How many mistakes are made

* How often hints are used

---

# Parts Of The System

## Experimental Application (`app.py`)

This is an application that people use to:

* Sign up for the study

* Choose how hard they want the tasks to be

* Choose what type of interface they want to use

* Do the tasks

* Record how they do on the tasks

People do **10 tasks to find information**.

---

## Analytics Dashboard (`dashboard.py`)

This is a tool that helps analyze the results.

The dashboard can:

* Show an overview of the data

* Look at how accurate the answersre

* Show the average time it takes to finish tasks

* Compare how many mistakes are made

* Look at how hard the tasksre

* Show statistics about the people in the study

* Look at how hints are used

* Export the data to a CSV file

---

# How The Experiment Works

1. People sign up for the study

2. They choose how hard they want the tasks to be

3. They choose what type of interface they want to use

4. They do the 10 tasks

5. They get hints if they are using the interface

6. The results are saved automatically

7. The outcomes are looked at using the dashboard

---

# How The Adaptive Interface Works

The interface changes based on how user did on previous tasks.

For example:

* If someone gives an answer →

* They get a hint on the task

For example:

> Hint: The thing you are looking for is in the half of the table.

---

# Collecting Data

The system records:

* When the task was done

* The persons ID

* The persons age

* What mode they were in

* How hard the task was

* The task number

* The task name

* The persons answer

* The correct answer

* If there was an error

* How long it took to finish the task

* If a hint was used

Here is an example of what the data looks like:

data/results_sample.csv

---

# Technologies Used

* Python

* Streamlit

* Pandas

* numpy

* matplotlib

---

# How The Project Is Organized

```text id="Ali"

Adaptive-User-Interface-Study/

│

├── app.py

├── dashboard.py

├── generate_dataset.py

├── requirements.txt

├── README.md

├──.gitignore

│

├── data/

│   └── results_sample.csv

│

└── screenshots/

```

---

# Installing The Project

To install the project you need to:

pip install -r requirements.txt

```

To run the experiment you need to:

streamlit run app.py

```

To run the dashboard you need to:

streamlit run dashboard.py

---

# Screenshots

## Setting Up The Experiment

![Setup](screenshots/setup.png)

---

## The Task Interface

![Task 1](screenshots/experiment_page.png)

![Task 2](screenshots/experiment_page2.png)

---

## Adaptive Hint

![Hint](screenshots/hint.png)

---

## Dashboard Overview

![Overview](screenshots/dashboard_Overview.png)

---

## Looking At The Data

![Dataset](screenshots/dashboard_dataset.png)

---

## Looking At The People In The Study

![Participant](screenshots/dashboard_participant.png)

---

## Looking At Mistakes

![Error](screenshots/dashboard_error_rate.png)

---

## Looking At How Hard The Tasks Are

![Difficulty](screenshots/dashboard_difficulty.png)

---

## Looking At How Hints Are Used

![Hint Dashboard](screenshots/dashboard_hint.png)

---

# Example Results

The current data, from the experiment is:

* 12 people participated

* Over 100 records

* 77.68% accuracy

* Time to finish tasks: 9.91 seconds

These results show that adaptive assistance can help users do tasks better.

---

# Using AI Tools

AI tools were used to help with brainstorming, debugging and writing documentation.

The person doing the study made all the decisions and checked the results.

---

# Area Of Research

The Adaptive User Interface Study is part of the Human–Computer Interaction (HCI) field.

Keywords:

Adaptive UI • User Behavior • Interaction Design • Usability • Experimental Research • Analytics