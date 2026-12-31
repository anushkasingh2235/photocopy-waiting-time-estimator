# Research

## Problem and person

The supplied report describes a photocopy shop in Guru Nanak Dev Colony, Bhalswa Dairy, Delhi.
It identifies Sharma Photocopy & Printing Centre and operator Rajesh Kumar.
The reported problem is estimating completion times when several orders arrive together.
Job size, work type and occupied equipment can affect the estimate.
The proposed tool calculates queue delay and processing time separately.

## Existing approaches

1. The reported approach is to estimate from page count and job type. It is quick, but the interview notes suggest that pending work can change the estimate.
2. A handwritten queue is another approach to evaluate. It can show order of arrival, but calculating completion times still requires estimates for each job. Confirm whether the shop uses this approach.

## Sources

[Python statistics documentation](https://docs.python.org/3/library/statistics.html)
The documentation describes mean and median.
It notes that the mean is sensitive to outliers.
The estimator uses median seconds per page for each job type.

[Python heapq documentation](https://docs.python.org/3/library/heapq.html)
The documentation explains min-heaps.
A min-heap exposes the smallest available value.
The estimator uses it to select the earliest available service station.
