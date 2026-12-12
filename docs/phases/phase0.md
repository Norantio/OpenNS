---
type: plan
status: in-progress
summary: "Phase 0 — Specification and decisions: goal, technical detail behind each step, and results"
created: 2026-12-12
related:
  - ROADMAP.md
  - 05-roadmap.md
---
# Phase 0 — Specification and decisions

**Goal:** turn the design documents into specifications precise enough that two teams could build compatible software from them, settle every open number, and check the fee rules in simulation before anyone writes chain code.

**Done when:** every parameter has a value, the simulation meets its target (idle, contested names return to circulation within a set period, and ordinary holders' fees stay predictable), and public review comments on spec 0.1 are answered or logged as issues.

Steps and ticks live on the [Roadmap](../ROADMAP.md). The reasoning behind each step is in the [development roadmap](../05-roadmap.md#phase-0-specification-and-decisions). This page holds the technical detail: designs, settings, numbers and test results. Put each under the step it belongs to.

## 0.1 Published design and setup

### Step 0.1.6: repo set up

Set up on 2026-12-12 with `/newproject` from `Norantio/claude-defaults`, adopted into the existing repo. The existing numbered design docs were kept as they are, with front matter added so the docs checker can read them.

## 0.2 Decision log and open parameters

### Step 0.2.1: decision log

The original plan called for a separate `decisions/` folder with one record per decision. The project system covers this instead: each decision is written into the design doc it belongs to, and the [Resolved log](../decisions/OPEN-ITEMS.md#resolved-log) lists them all with dates.
