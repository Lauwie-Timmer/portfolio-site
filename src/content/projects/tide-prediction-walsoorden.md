---
title: When can ships safely pass Walsoorden?
summary: Predicting the water level in the Western Scheldt from five years of measurements, to find the time windows when large ships can pass the shoal.
stage: Year 1
course: Modeling and programming, Module 3 project
period: "2023"
year: 2023
order: 7
status: draft
role: "TO FILL"
team: { size: 4, members: ["Dinu Cocianu", "Sam Hallett", "Enzo Aiello"] }
methods: ["Signal processing", "Fourier analysis", "Shannon sampling theorem"]
tools: ["Python"]
todo:
  - "Your own role"
  - "Result: how accurate were the predictions?"
  - "A water level plot (our own report is not in the docs folder yet)"
  - "What I learned"
---

## The question

Ships with a draft of more than 13 meters can only pass the bend at Walsoorden in the Western Scheldt around high tide. The task: predict when the water is at least 1.50 m above NAP on given days.

## Our approach

We used five years of water level measurements (March 2018 to March 2023) and treated the tide as a signal. With Fourier analysis and Shannon's sampling theorem we reconstructed and extrapolated it to predict the safe time windows.

## Result

## What I learned
