# ds4 reports

Snapshot reports and analyses related to the [ds4](https://github.com/antirez/ds4)
inference engine and the [Entrpi/ds4](https://github.com/Entrpi/ds4) fork.

## Index

| Date | Report | Notes |
| --- | --- | --- |
| 2026-05-18 | [ds4_fork_state_2026-05-18.html](ds4_fork_state_2026-05-18.html) | State of the fork vs `antirez/ds4` main at merge-base `c9dd9499`. 118 commits, 30k LOC, three pillars: mmq lift, in-process VMM arena + weight server, proof harness. |
| 2026-12-11 | [ds4_engine_explainer_2026-12-11.html](ds4_engine_explainer_2026-12-11.html) | How the engine works and why it is fast, for programmers new to inference engines and CUDA. Every token is a 9.6 GB read, so one GB10 has a 39 ms floor per token; v0.7.0 (`748a52d`) measures 48.2 ms. Covers the three levers, a scorecard against the floor, and the open gaps. |
