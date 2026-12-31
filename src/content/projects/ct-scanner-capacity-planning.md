---
title: How many CT scanners does a hospital need?
summary: A scheduling model for a hospital's CT department that decides, slot by slot, which patient to scan, and shows how many scanners are really needed.
stage: Year 2
course: Stochastic Models in Practice, Module 8 project "Presenting to management"
period: "2025"
year: 2025
featured: true
order: 2
status: draft
role: "TO FILL: my part of the model, code and report"
team: { size: 2, members: ["Omar Fazry"] }
methods: ["Stochastic dynamic programming", "Value iteration", "Discrete event simulation", "Queueing"]
tools: ["Python"]
cover: images/projects/ct-scanner/two-scanner-week.png
coverAlt: Simulated week with two scanners, showing cumulative reward, patients scanned per type and waiting room population.
todo:
  - "Your own role in the project (who did what)"
  - "Ask Omar whether the plots and report may be shown"
  - "What I learned"
  - "Add a link to the report if you may publish it"
---

## The question

Hospital management asked how many CT scanners their department needs, what the weekly schedule should look like, when to plan outpatients and when to keep slots free for emergency patients and inpatients, and which patient to call next from the waiting room.

## Our approach

We split the working day into 32 slots of 15 minutes and modeled arrivals of emergency patients and inpatients as random processes, with outpatients either arriving on time or not at all. At the start of every slot the model decides which waiting patients to scan, using a stochastic dynamic program solved with value iteration. We then simulated whole weeks to compare one, two and three scanners, first with a fixed weekly blueprint and then with a dynamic one.

## Result

- With one scanner, the policy keeps scanning outpatients, inpatients pile up and the day ends with high closing penalties.
- With two scanners the waiting room is empty at the end of every simulated day and inpatients and outpatients are scanned about equally.
- A third scanner barely improves the result, so two scanners already perform close to the brute force option.

## What I learned
