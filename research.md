# Research

## Problem and person

The problem is estimating waiting time at Sharma Photocopy & Printing Centre in Bhalswa Dairy, Delhi.
The shop owner, Rajesh Kumar, handles printing, photocopying and binding orders.
When several customers arrive together, estimating completion times becomes difficult.
Page count, job type and available equipment affect processing time.
The proposed tool estimates queue delay and processing time separately.

## Existing approaches

### 1. Manual time estimation

The shopkeeper estimates completion time using page count and job type.

This is quick, but multiple pending orders can make the estimate difficult to calculate.

### 2. Handwritten queue register

A handwritten register can record orders in arrival order.

It helps track pending orders, but calculating each customer's waiting time still requires manual estimation.

The proposed tool calculates estimated waiting time using job sizes and available stations.

## Sources

### 1. Python statistics documentation

[Python statistics documentation](https://docs.python.org/3/library/statistics.html)

The documentation explains mean and median.
It discusses the effect of outliers on the mean.
I used the median to estimate processing time per page.

### 2. Python heapq documentation

[Python heapq documentation](https://docs.python.org/3/library/heapq.html)

The documentation explains how a min-heap works.
A min-heap makes the smallest value available quickly.
The tool uses it to find the earliest available station.