# Fieldwork – Photocopy Shop Waiting-Time Estimator

## 1. Project context

This project addresses a common problem faced by photocopy and printing shops: estimating how long a customer's work will take to complete.

Different jobs require different processing times. A small printing order may be completed quickly, while binding or a larger photocopy order may take longer. When several orders are being handled, estimating completion time becomes more difficult.

The purpose of this project is to provide approximate completion-time estimates using observed job durations.

## 2. Shop and person

- **Shop name:** Sharma Photocopy & Printing Centre
- **Location:** Guru Nanak Dev Colony, Bhalswa Dairy, Delhi – 110042
- **Person:** Rajesh Kumar
- **Role:** Owner/operator

The shop and person are identified for this project. Replace or confirm these details only with information you personally collected during the visit.

## 3. Conversation record

The following conversation points should be verified against your own notes before the project is submitted:

1. Completion time depends on job type and page count.
2. Multiple pending orders and large jobs can cause delays.
3. Paper shortages, printer problems, binding and file-formatting issues can affect completion time.

Write the person's exact words here after the real conversation. Do not present preparation notes or AI-generated possibilities as a verified interview.

Record the specific statement that changed the project plan and explain how it influenced the estimator.

## 4. Dataset analysis

The 20 records in `data.csv` contain job type, page count, start timestamp and end timestamp.

Processing duration is calculated by subtracting start time from end time.

| Job type | Number of jobs | Average duration |
| --- | ---: | ---: |
| Print | 9 | 3.56 minutes |
| Photocopy | 7 | 4.29 minutes |
| Binding | 4 | 12.25 minutes |
| **Overall** | **20** | **5.55 minutes** |

Binding jobs have a higher average recorded duration than printing and photocopying jobs. Printing records range from 2 to 6 minutes, while the four binding records range from 10 to 15 minutes.

The timestamps overlap. The estimator therefore schedules work across interchangeable stations rather than assuming every job is completed sequentially.

## 5. Dataset and collection method

The project uses `data.csv` with these columns:

- `job_id`
- `job_type`
- `pages`
- `start_time`
- `end_time`

Before submission, document the real collection method in this section:

- The exact date and time of observation.
- The physical position from which timings were observed.
- The timing instrument used.
- How page counts were obtained.
- Which records were direct observations and which, if any, were estimated.
- Any missing or rejected observations.

Do not replace real observations with generated or fictional values.

## 6. Photographic evidence

The project includes:

- [Shop setup](photos/shop-setup.jfif)
- [Printer](photos/printer.jfif)

Add the original timestamped photographs taken by you at the shop. Keep unedited originals in the repository or record an independent source for their timestamp and location. The existing files should not be described as verified visit evidence unless their provenance can be confirmed.

## 7. Data provenance and verification

The CSV was supplied with the project preparation materials. The original observation notes, interview transcript and independently readable photo metadata are not available in the repository. This project does not itself prove that the visit, interview or timings occurred.

The person submitting the project must personally confirm or replace every fieldwork and data claim.

## 8. Project limitations

- The dataset contains 20 records.
- Processing duration is not necessarily the same as customer waiting time.
- Queue position and pending jobs are not part of the dataset.
- Machine and staff availability can change actual completion times.
- Interruptions, paper shortages and technical problems are not modeled.
- Estimates are approximate and should not be treated as guaranteed completion times.

## 9. Conclusion

The project demonstrates why job type and service capacity should be considered when estimating photocopy and printing completion times.

The tool currently provides a working implementation and unit tests. Real fieldwork evidence must come from the person's original visit, conversation and observations.
