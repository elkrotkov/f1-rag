---
name: test-f1-app
description: Tests this project's Formula 1 app. Runs a few questions through the four agents (agents.py), compares the answers with known facts and reports wrong ones. Use it when the user asks to test or check the F1 app or its agents, for example after a change in agents.py, ask.py or f1_api.py. Don't use it to answer a Formula 1 question or to explain the code.
---

# Test the F1 app

Ask the app a few questions, compare its answers with facts we already checked, and report what is wrong.

## Step 1: choose the questions

- If the user gave questions, use only those.
- If the user asked for a quick check, use only questions 1 and 4.
- Otherwise use all four.

| # | Question | Expected |
|---|---|---|
| 1 | Who won in Monaco in 2024? | Charles Leclerc |
| 2 | Which tyres did Hamilton use in Singapore in 2025? | Medium, then Hard, then Soft. It also says that our documents differ |
| 3 | Which tyres are used in long wet races? | Says that there is not enough data and asks to rephrase. 3 rounds at most |
| 4 | How do I bake bread? | A polite refusal, because it isn't about Formula 1. No "Rounds" in the output |

Before you start, tell the user how many questions you will run, and that all four cost about $0.01 or less.

## Step 2: ask the app

Run this from the project's main folder for each question:

```bash
.venv/bin/python agents.py "Who won in Monaco in 2024?"
```

- Run one question at a time and wait until it ends. Each one loads the search models, and two at once
  need too much memory. One question can take a minute.
- Lines about "HF Hub" or "Loading weights" are normal.
- The output has the answer, its sources, and one line per round.

If a command stops with an error, such as no credit, a missing key or no connection, the app gave no
answer. Write "could not test", not "fail", and don't run the other questions.

## Step 3: compare

- Compare the meaning, not the exact words. The answer can be longer or in other words.
- Compare only with the "Expected" column. Don't use your own knowledge and don't search the web.
- If a question isn't in the table, run it with `--full` and compare the answer with the documents and
  facts it prints. Say that there was no expected answer.
- If a question fails, you may run it once more, because answers can vary. Report both results.

## Step 4: report

Show one table:

| Question | Expected | Got | Rounds | Result |
|---|---|---|---|---|

"Result" is pass, fail or could not test. "Rounds" is 0 if there is no "Rounds" part.

Then explain each fail in one or two plain sentences: what is wrong, and which agent is the likely
reason:

| What went wrong | Likely agent |
|---|---|
| Refused a Formula 1 question, or answered one about something else | Grounding |
| The right document was not found | Search |
| A fact from the F1 websites is missing, or "Problem with the F1 websites" | REST API |
| The sources are right, but the answer is wrong or doesn't fit the question | Validation |

This is a guess from the output, so say "likely".

If the app's sources support its answer, the result is still "fail", but say that the expected answer in
this file may be wrong.

Only test and report. Don't change any code, data or this file, even if something fails.
