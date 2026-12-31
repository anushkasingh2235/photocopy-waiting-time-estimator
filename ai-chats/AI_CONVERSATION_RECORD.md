# AI Conversation Record – Smart Photocopy Shop Waiting-Time Estimator

**AI tool:** ChatGPT  
**Project:** Smart Photocopy Shop Waiting-Time Estimator  
**Date:** 30–31 December 2026  
**Purpose:** Record of AI assistance during project planning, implementation, testing and documentation.

**Transparency note:** This document summarizes project-related assistance available in the conversation. It is not a verbatim export of the complete conversation.

## Conversation 1: Understanding the assignment

**User request:** Help understand the one-day take-home assignment and identify what needs to be submitted.

**AI assistance:** ChatGPT explained the assignment requirements, including identifying a practical problem affecting a real person, conducting an in-person visit and conversation, collecting at least 20 genuine data entries, building a working tool using the collected data, writing research and fieldwork documentation, adding automated tests, recording a short demonstration, publishing the project in a public GitHub repository and maintaining an `ai-chats/` folder containing AI assistance records.

ChatGPT also explained that genuine fieldwork and original observations are essential.

## Conversation 2: Choosing the project idea

**User request:** Help develop a useful project idea for a photocopy and printing shop.

**AI assistance:** ChatGPT helped develop the idea of a Smart Photocopy Shop Waiting-Time Estimator.

The application would estimate approximate job completion time using job type, page count, previously recorded processing durations, pending jobs, available service stations and existing station workload. The discussion focused on creating a small command-line application using Python and CSV rather than building an unnecessarily complex web application.

## Conversation 3: Dataset and CSV structure

**User request:** Help prepare the dataset format for the estimator.

**AI assistance:** ChatGPT discussed a CSV structure containing:

```csv
job_id,job_type,pages,start_time,end_time
```

The fields represent a unique job identifier, the type of photocopy or printing work, the number of pages, the recorded start timestamp and the recorded completion timestamp.

ChatGPT explained that processing duration could be calculated by subtracting the start time from the end time. It also highlighted that job-processing duration and total customer waiting time are not necessarily the same.

## Conversation 4: Python implementation

**User request:** Help structure the Python estimator.

**AI assistance:** ChatGPT discussed the following functions:

- `load_jobs()` reads job records from CSV.
- `duration()` calculates processing duration for a particular job type.
- `parse_queue()` validates pending queue inputs.
- `estimate()` calculates approximate completion times while considering service stations and workload.

The discussion also covered input validation and handling situations where a job type has no recorded observations.

## Conversation 5: Testing and debugging

**User request:** Review the unit tests for the estimator.

**AI assistance:** ChatGPT reviewed the supplied `test_estimate.py` code. The seven tests cover loading records from CSV, estimation with parallel service stations, handling a busy station, invalid queue inputs, missing job-type observations, invalid CSV timestamps and invalid station configurations.

ChatGPT recommended running the test suite with:

```sh
python -m unittest -v test_estimate.py
```

The tests use Python's built-in `unittest` framework and temporary CSV files for testing input handling.

## Conversation 6: Analysing the dataset

**User request:** Review the 20 CSV entries and calculate average job durations.

**AI assistance:** ChatGPT calculated the following summary from the supplied CSV:

| Job type | Number of jobs | Average duration |
| --- | ---: | ---: |
| Print | 9 | 3.56 minutes |
| Photocopy | 7 | 4.29 minutes |
| Binding | 4 | 12.25 minutes |
| **Overall** | **20** | **5.55 minutes** |

ChatGPT identified that binding jobs had a higher average recorded duration than printing and photocopying jobs. It also highlighted overlapping timestamps, which suggest that jobs were not necessarily handled sequentially.

## Conversation 7: Fieldwork documentation

**User request:** Help prepare `fieldwork.md` for the project.

**AI assistance:** ChatGPT helped organise the documentation into visit details, the conversation with the shop operator, observations from the dataset, a dataset description, photographic evidence, project limitations and data provenance.

ChatGPT also warned against presenting hypothetical shop details, interview responses or simulated data as genuine fieldwork. It explained that original observations and verified evidence should be used when describing a real visit.

## Conversation 8: README and project submission

**User request:** Help organise the project documentation and prepare the submission.

**AI assistance:** ChatGPT discussed the project structure, including the source code, data, tests, research, fieldwork, reflection, README, demonstration and `ai-chats/` directory.

It also provided guidance on documenting installation and execution commands, explaining the estimator's limitations, including actual program output, running automated tests, recording a demonstration and publishing the repository on GitHub.

## Conversation 9: Demo recording

**User request:** Explain how to record the project demonstration on Windows.

**AI assistance:** ChatGPT suggested using Xbox Game Bar with `Win + Alt + R`. The suggested demonstration included introducing the problem, explaining the CSV dataset, running the estimator, demonstrating different job and queue inputs, and explaining the limitations of the estimates.

## Conversation 10: Final project review

**User request:** Help check what remains before submission.

**AI assistance:** ChatGPT provided a final checklist covering project source files, dataset and data provenance, unit tests, README instructions, fieldwork evidence, personal reflection, the demonstration recording, GitHub publication and AI conversation documentation.

ChatGPT emphasized that genuine fieldwork, original evidence and actual project outputs should not be replaced with invented information.

## Important technical clarification

The current CSV records contain job start and end timestamps. Their calculated durations represent recorded processing durations, not necessarily the total time a customer waited.

The estimator should therefore be described as an approximate processing and queue-time estimation tool, with this limitation clearly documented.

## Record limitations

This file is a summary of project-related AI assistance. It does not contain the complete original message-by-message transcript or separate exports from any other AI tool.

It should not be treated as evidence of a visit, interview or data collection. Those facts must be supported by the user's own fieldwork records and original timestamped photographs.
