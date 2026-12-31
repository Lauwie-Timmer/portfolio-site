---
title: My own simplex solver
summary: The simplex method for linear programs implemented from scratch, including dual solutions and proofs when a problem is unbounded or infeasible.
stage: Year 3
course: Linear optimization
period: "2026"
year: 2026
order: 6
status: draft
role: "TO FILL"
team: { size: 0 }
methods: ["Simplex method", "Duality", "Farkas lemma", "Pivot rules"]
tools: ["Python"]
todo:
  - "Team size and members, your own role (the slides mention L and M)"
  - "Result: what the solver can handle, a test example"
  - "The flow chart from the slides as an image"
  - "What I learned"
---

## The question

Linear programs show up everywhere in planning and logistics. How do you build a solver that not only finds the optimum, but also proves it when there is no solution or no finite optimum?

## Our approach

We implemented the primal simplex method with a chosen pivot rule, a step that brings any LP into standard form, the dual solution, an unbounded ray when the objective can grow forever, and a Farkas vector that proves infeasibility.

## Result

## What I learned
