---
title: Fast graph isomorphism in Python
summary: A team project to decide whether two graphs are structurally identical and to count their automorphisms, made faster step by step and backed by benchmarks.
stage: Year 2
course: Algorithms & data structures and Discrete mathematics, Module 7 project
period: "2024"
year: 2024
featured: true
order: 3
status: draft
role: "TO FILL"
team: { size: 0 }
methods: ["Color refinement", "Branching", "Automorphism counting"]
tools: ["Python"]
todo:
  - "Team size and members, your own role"
  - "Result: speedup of the fast version on the larger instances (table from the documentation)"
  - "A visual: benchmark table or a small graph after color refinement"
  - "What I learned"
---

## The question

Two graphs are isomorphic when you can relabel the vertices of one to get the other. Checking this, and counting how many such relabelings a graph has with itself, is easy for small graphs but explodes for large ones.

## Our approach

We implemented color refinement to split vertices into classes that any isomorphism must respect, and added branching for the cases where refinement alone is not enough. We built a basic and a fast version of the counting algorithm and measured the effect of every feature with computation times on the provided problem instances.

## Result

## What I learned
