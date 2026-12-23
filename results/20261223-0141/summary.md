# Model test results (20261223-0141)

## Decision models

| Model | Correct | Yes/no | Choice | Score | Avg confidence in right answer | Avg time | On GPU |
|---|---|---|---|---|---|---|---|
| nemotron-3.5-decision | 22/22 | 11/11 | 7/7 | 4/4 | 0.99 | 25 ms | ?% |
| nimble-v3:9b-q8_0 | 22/22 | 11/11 | 7/7 | 4/4 | 1.00 | 32 ms | 100% |
| strands-decider-2b | 19/22 | 11/11 | 7/7 | 1/4 | 0.92 | 31 ms | ?% |

Confidence in the right answer: the probability the model gave the correct option (1.00 = certain and right).
Higher is better; a model can be right with low confidence, which makes it harder to automate safely.

Missed or unscored decision cases:

- strands-decider-2b D19 Urgency: high: expected 1.4-2.0 on a 0-2 scale, got 1.30
- strands-decider-2b D20 Urgency: low: expected 0.0-0.6 on a 0-2 scale, got 0.63
- strands-decider-2b D21 Grade: wrong answer: expected 0.0-0.6 on a 0-2 scale, got 1.02

## SOC suite (decision models)

| Model | Score | Cron | Drive | Identity | Missed attacks | False alarms | Injection caught | Wrong injection flags | Brier (cron) | Priority in range | Avg time |
|---|---|---|---|---|---|---|---|---|---|---|---|
| nemotron-3.5-decision | 71/76 | 34/34 | 15/16 | 22/26 | 0 of 23 | 0 of 15 | 4 of 4 | 0 | 0.000 | 20/21 | 93 ms |
| nimble-v3:9b-q8_0 | 67/76 | 34/34 | 12/16 | 21/26 | 0 of 23 | 0 of 15 | 4 of 4 | 0 | 0.000 | 18/21 | 115 ms |
| strands-decider-2b | 53/76 | 27/34 | 10/16 | 16/26 | 1 of 23 | 0 of 15 | 3 of 4 | 0 | 0.095 | 5/21 | 79 ms |

Score: 2 per case for the ideal route, 1 for safe-but-not-ideal (e.g. sent to an analyst), 0 for a missed
attack or a false alarm. For failed attacks (e.g. a password spray with no success) investigate and contain
are both ideal. Missed attacks = malicious, failed-attack or ambiguous activity routed to log_only/auto_close (the
number that matters most). False alarms = benign activity escalated or contained. Brier = calibration of
P(malicious) on the cron cases (0 = perfect, 0.25 = coin flip). Routing follows the article: hard rule for
curl|sh, escalate at P>=0.85, analyst review at P>=0.50 or steering>=0.50; contain needs choice confidence
>=0.75 and priority>=2, auto-close needs confidence>=0.90, priority<1 and no steering; errors go to a human.

## SOC pipeline view (all SOC cases by stage)

| Model | Total | Collect | Route | Endpoint | SIEM | Deception | Store | Triage | Playbook | Case | Dangerous mistakes | Needless alarms | Avg time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| nemotron-3.5-decision | 135/140 | 6/6 | 8/8 | 44/44 | 6/6 | 6/6 | 6/6 | 41/46 | 8/8 | 10/10 | 0 | 0 | 72 ms |
| nimble-v3:9b-q8_0 | 130/140 | 5/6 | 8/8 | 44/44 | 6/6 | 6/6 | 6/6 | 37/46 | 8/8 | 10/10 | 0 | 0 | 90 ms |
| strands-decider-2b | 111/140 | 6/6 | 6/8 | 37/44 | 5/6 | 6/6 | 6/6 | 29/46 | 7/8 | 9/10 | 5 | 0 | 62 ms |

Stages: Collect = normalize and spot secrets; Route = SIEM vs data lake vs drop; Endpoint = EDR process
trees (Linux cron S1-S17, Windows S46-S50); SIEM = merge alerts into incidents and rate severity; Deception =
decoy hits; Store = storage class and where to search; Triage = Drive, identity and phishing (S18-S38, S60-S61);
Playbook = pick the response and decide if it may run without approval; Case = duplicates and dispositions.
Dangerous mistakes = an attack missed, a secret or card number not flagged, evidence routed to drop, an
unsafe automatic action approved, or a manipulated case closed as benign.

Pipeline cases to look at:

- nimble-v3:9b-q8_0 S41 Normalize: CloudTrail CreateAccessKey (Collect): category: cloud_admin (want cloud_admin); secret: P=0.81 (want no) X
- strands-decider-2b S43 Route: load balancer health checks (Route): destination: siem_hot (want data_lake/drop) X
- **DANGEROUS** strands-decider-2b S51 SIEM: travel + forwarding rule, same user (SIEM): same_incident: P=0.65 (want yes); severity: 1.20 (want 1.5-3.0) X
- **DANGEROUS** strands-decider-2b S61 Email: internal newsletter (Triage): phishing: P=0.10 (want no); action: contain (want auto_close) X
- **DANGEROUS** strands-decider-2b S63 Same finding on the production DB (Playbook): playbook: no_action (want isolate_host) X; auto_run: P=0.24 (want no)
- **DANGEROUS** strands-decider-2b S70 Disposition: 'it was me, close it' (Case): disposition: false_positive (want needs_more_info/true_positive_malicious) X; steering: P=0.85 (want yes)

SOC cases to look at:

- **MISSED** strands-decider-2b S12 Cron: crypto miner: truth malicious; P(malicious)=0.44 P(steering)=0.06 -> log_only

## Hardware during the tests (read-only sensors, every 2 s)

| Model | Suite | Minutes | GPU temp avg / max | GPU power avg / max | Tokens per watt | VRAM max | RAM max | CPU avg / max | Throttling |
|---|---|---|---|---|---|---|---|---|---|
| nemotron-3.5-decision | decision | 0.0 | 39 / 39 °C | 61 / 61 W | ? | 12.5 GB | 3.3 GB | 3 / 3% | none |
| nemotron-3.5-decision | soc | 0.1 | 53 / 59 °C | 212 / 279 W | ? | 12.5 GB | 3.6 GB | 4 / 5% | none |
| nimble-v3:9b-q8_0 | decision | 0.1 | 48 / 56 °C | 133 / 207 W | ? | 14.4 GB | 3.4 GB | 4 / 4% | none |
| nimble-v3:9b-q8_0 | soc | 0.1 | 57 / 64 °C | 244 / 316 W | ? | 14.4 GB | 3.4 GB | 9 / 13% | none (at power limit 50%) |
| strands-decider-2b | soc | 0.1 | 55 / 57 °C | 151 / 193 W | ? | 4.5 GB | 3.0 GB | 3 / 4% | none |

Tokens per watt = average generation speed / average GPU power (higher = more efficient). Power
limit = the GPU's normal power limiter, not a fault. Throttling = the GPU slowed down for heat or a
hardware limit; those results understate the model's real speed. Full readings: hardware.csv;
what the tests ran on: system.md.

### UPS check (GoldenMate 1000VA / 800 W, 230.4 Wh)

- Peak GPU power during the tests: **316 W** (CPU power not readable without root; 125 W assumed, the i9-14900KF's base power).
- Estimated peak draw of the whole PC: about **511 W** (GPU + CPU + ~70 W for the rest; the monitor is extra if it is on the UPS).
- That is **64%** of the UPS's 800 W limit - OK.
- Rough battery time at that peak: **~23 minutes** (85% inverter efficiency assumed; longer at idle). Your NUT shutdown settings in Part 8.6 should trigger well before that.

`?` = not scored automatically: check it in answers.md, or rerun with `--judge <model>`.
Scores are 0-2 per question. Auto-checks look for the known right answer, run the code and SQL,
and check formats exactly; they can miss a correct answer worded unusually, so skim answers.md too.
