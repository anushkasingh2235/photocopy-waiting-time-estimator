# Photocopy waiting-time estimator

A Python command-line tool estimates queue delay and processing time from recorded job durations.

## Run

Requires Python 3.10 or later. No external packages are needed.

~~~sh
python estimate.py --job print:20 --queue photocopy:10 bind:30 --stations 2
python -m unittest -v
~~~

To include work already in progress, provide remaining minutes on occupied stations.

~~~sh
python estimate.py --job print:20 --queue bind:30 --stations 2 --busy-minutes 4 7
~~~

The queue lists jobs ahead of the target in arrival order. Types are `print`, `photocopy` and `bind`. The station count represents interchangeable worker and equipment sets. Unspecified stations start idle.

## Data and analysis

The supplied table is in `data.csv`. It contains 20 entries spanning 10:00 to 10:45. Processing duration is end time minus start time.

| Type | Jobs | Mean duration |
| --- | ---: | ---: |
| Print | 9 | 3.56 min |
| Photocopy | 7 | 4.29 min |
| Bind | 4 | 12.25 min |

The shortest duration is 2 minutes and the longest is 15 minutes. These durations do not measure time spent waiting before service.

## Method

The tool calculates median seconds per page for each type and multiplies by the requested page count. It schedules queued jobs on the earliest available station, then reports the target's wait, processing duration, total time and local completion time.

## Limitations

The model assumes linear time per page, interchangeable stations and first-come-first-served scheduling. Binding setup, separate equipment, formatting, breakdowns and priority orders are not modeled. Overlapping service times alone cannot establish customer wait times. The supplied data has not been independently verified.

## Results

One execution of the first command produced

```text
Estimated queue wait: 2.8 minutes
Estimated processing: 6.0 minutes
Estimated time until completion: 8.8 minutes
Estimated completion: 22:51
Historical observations: 20
```

The completion time changes with the local clock.

## Demonstration

[Watch the three-minute demonstration](demo/photocopy-demo.mp4)

The recording is 3 minutes 8 seconds.

## Project files

- [Fieldwork notes and photo links](fieldwork.md)
- [Research](research.md)
- [Reflection](reflection.md)
- [Shop setup image](photos/shop-setup.jfif)
- [Printer image](photos/printer.jfif)

## Submission checklist

- Confirm the field notes and data against your original observations. The uploaded images have no readable EXIF capture date.
- Ensure the reflection was written independently, as required.
- Export the AI chats used for this project into `ai-chats/`. The chat export was removed from this package at your request.
- Use your genuine Git history. The assignment asks for five commits spread across the day, beginning with the research decision in the first hour. Do not backdate commits.
- Publish the repository and email its link to Firai within the deadline.
