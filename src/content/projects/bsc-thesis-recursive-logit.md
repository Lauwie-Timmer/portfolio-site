---
title: Well-posedness of the Recursive Logit model
summary: When does a widely used route choice model break down in road networks with cycles, and can it be fixed without changing what the model means? My bachelor thesis.
stage: Bachelor thesis
course: BSc Applied Mathematics, bachelor assignment (Modules 11 and 12)
period: "2026"
year: 2026
featured: true
order: 1
status: draft
role: Individual research project
team: { size: 1 }
supervisors: ["Dr. Ir. J. Goseling", "Dr. Ir. O.A.L. Eikenbroek"]
methods: ["Markov decision processes", "Stochastic route choice", "Discounting", "Simulation"]
tools: ["Python", "NumPy", "LaTeX"]
cover: images/projects/bsc-thesis/triangle-mu0.5.png
coverAlt: Turn fractions on a small triangle network as the discount factor goes from 0 to 1 (scale parameter μ = 0.5).
links: []
todo:
  - "Check the Result section against the final thesis"
  - "What I learned: 2 or 3 sentences in your own words"
  - "Link to the final thesis PDF or the UT repository"
  - "Add the network diagram from the pitch deck as a second image"
  - "Check the tools list (LaTeX?)"
---

## The question

Route choice models predict which path a traveler takes through a road network. The Recursive Logit model does this without listing all possible paths: it treats a trip as a sequence of link choices and solves a Markov decision process for the value of every point in the network. Those values give the probability of each turn.

The catch is that real road networks contain cycles. Under some conditions a traveler can collect positive expected utility by driving around a cycle, the value functions diverge and the model has no solution at all.

## My approach

I investigated under which conditions the model is well posed, and looked for ways to get realistic results without changing the scale parameter μ, because that parameter should come from data rather than be tuned for convenience. I tested each idea on small test networks that I built and simulated in Python.

## Result

- Changing the utilities does not solve the problem: scaling them is the same as rescaling μ, and adding a constant penalizes paths with more links and distorts the turn fractions.
- The discounted version of the model always gives realistic, positive turn fractions, but on networks where the original model is ill posed, the turn fraction towards the destination goes to zero as the discount factor approaches one. It does not recover the original behavior.
- I derived a local well-posedness condition for nodes on a cycle, and showed that at the breaking point every traveler entering the cycle is trapped in it with probability one.

![Turn fractions on the triangle network for μ = 2.3](/images/projects/bsc-thesis/triangle-mu2.3.png)

## What I learned
