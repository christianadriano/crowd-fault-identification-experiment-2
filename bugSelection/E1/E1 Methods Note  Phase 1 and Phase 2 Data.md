# Methods Note: Phase 1 and Phase 2 Data in Experiment 1

Experiment 1 ran in two phases, from October 24 to October 29, 2014. No worker took part in both. The consent_date values are in UTC, and so are all dates in this note unless marked as server time. The server clock ran at UTC−4. Phase 2 started on the evening of October 25 in server time, which was already October 26 in UTC.

| | Phase 1 | Phase 2 |
|---|---|---|
| Worker ID suffix | `_1` | `_2` |
| Dates, server time (UTC−4) | Oct 24–25, 2014 | Oct 25–29, 2014 |
| Dates, UTC | Oct 24–25, 2014 | Oct 26–29, 2014 |
| Server log | consent_Run1-Total-25oct.log | consent_Run2-28oct.log |
| Workers with answers | 403 | 374 |
| Answer rows | 2,899 | 2,734 |
| Workers with survey | 252 | 230 |

Workers in both phases did the same steps. They gave consent, took a four-question qualification test, answered microtasks and could fill in a final survey. The test results were logged in both phases. The original consolidated file had test scores only for phase 2. We added the phase 1 scores from the phase 1 server log. Log workerId N matches worker_id N_1. We checked this match against the consent date for all 403 phase 1 workers and against the session ID for all 252 who sent the survey. Every check agreed. The phase 2 scores and surveys in the file also match the phase 2 log exactly.

The grade is the number of correct test answers, from 0 to 4. This holds for every test entry in both logs.

## Missing Demographics

Demographics come from the final survey. 813 answer rows have none, with 379 in phase 1 and 434 in phase 2. These workers have no survey entry in either log. They most likely stopped before the end. They answered about 2.5 (phase 1) and 3 (phase 2) microtasks on average. Phase 1 workers who sent the survey answered 10 each. We kept their answers and marked the demographic fields as missing.

## Cleaning Steps

1. We removed repeated answers by the same worker to the same microtask. If the answers were the same, we kept the first one. Most of these repeats were logged about 0.22 s apart, so we treat them as double logging. For the three pairs with different answers, we kept one answer chosen by hand. 1505_1 on microtask 10 kept PROBABLY_NOT, 1268_2 on 174 kept the first YES and 1299_2 on 189 kept NO.
2. We fixed a mislabeled microtask ID for worker 1299_2. In the earlier file, the Hystrix row was labeled 189 and one VectorClock row was labeled 162. The corrected file swaps the two labels.
3. We padded missing fields with `?` and quoted the text fields so that the file is valid ARFF.
4. We added a confidence field next to the answer. See the section below.

The final file has 5,633 answer rows. Each worker and microtask pair appears once.

## Confidence Field

We derived a confidence level from each answer. YES and NO are high, PROBABLY_YES and PROBABLY_NOT are low and I_CANT_TELL is neutral. The field records how sure the worker was, not whether the answer was right. The final file has 1,814 high, 2,294 low and 1,525 neutral answers.

## Known Issues

- Worker 39_1 entered 33 for years of programming, country and age. We kept these values but suggest leaving this worker out of any demographic analysis.
- Workers 899 and 980 in phase 1 sent the survey more than once. The answers agree, except that 980 added text to the feedback.
- The time stamp is only a time of day in server time (UTC−4). The date comes from consent_date, which is in UTC.
- The ARFF header gave October 20, 2014 as the experiment date. No log entry or answer row is from before October 24. The header now says October 24–29, 2014.
