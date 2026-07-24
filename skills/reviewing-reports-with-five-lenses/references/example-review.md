# Worked example: AI sales forecast pilot

## Input

Launch a six-week AI weekly sales forecast pilot for 50 regional sales managers. Each manager currently spends about four hours a week preparing reports. The goals are to reduce that work to one hour and lower forecast error from 18% to 12%. Data syncs daily, but roughly 7% of records have no industry field. The VP of Sales is the sponsor. A privacy review has not been completed.

## Review brief

- `[FACT]` Objective: reduce reporting time and forecast error.
- `[FACT]` Decision-maker: VP of Sales. Requested decision: approve a six-week, 50-person pilot.
- `[FACT]` Constraints: 7% missing industry fields; privacy review incomplete.
- `[UNKNOWN]` Manager adoption, error definition, exit criteria, and privacy review duration.

## Round 1: independent lenses

### 1. Contrarian

| Failure mode | Causal chain | Earliest warning | impact / likelihood / confidence | Smallest mitigation |
|---|---|---|---|---|
| Missing data creates segment bias | Missing industry field → model mismatch → manager distrust | Error spikes in specific regions | High / Medium / Medium | Establish missingness and error baselines by segment |
| Time savings never materialize | Automated report launches → managers still verify manually → workload stays high | High dual-process usage | Medium / High / Medium | Define which legacy steps the pilot replaces |
| Privacy review blocks launch | Data use remains unreviewed → compliance objection → pilot delay | Open privacy questions remain unresolved | High / Medium / High | Make privacy approval a launch gate |

### 2. Interrogator

| Question | Hidden assumption | Evidence status | What would disprove it |
|---|---|---|---|
| Are 18% and 12% calculated with the same error definition? | The metrics are directly comparable | `[UNKNOWN]` | Different formulas, samples, or periods |
| Why 50 managers and six weeks? | The sample and duration are sufficient | `[UNKNOWN]` | Power or seasonality analysis says otherwise |
| Why would the reviewer buy in? | Time and accuracy gains exceed cost and risk | `[INFERENCE]` | No measurable economic value |
| Who bears the cost of a wrong prediction? | Human review can absorb the risk | `[UNKNOWN]` | Decisions become automated without a human gate |
| Is the 7% missingness concentrated in critical regions? | Missingness is approximately random | `[UNKNOWN]` | Missing records cluster in important segments |

### 3. Opportunist

| Opportunity | Value mechanism | Prerequisite | Cheapest experiment | Downside |
|---|---|---|---|---|
| Start in data-complete regions | Prove forecasting value faster | At least one stable region | Ten-person, two-week controlled pilot | Weaker generalizability |
| Turn missingness into a governance KPI | Improve the data asset while piloting AI | Named field owner | Weekly missingness dashboard | Added governance effort |
| Show prediction ranges, not only point estimates | Improve trust and decision quality | Calibrated model | Compare adoption with and without ranges | More complex interface |

### 4. Outsider

Plain-language restatement: use AI to help sales managers estimate future sales faster and more accurately.

- `[UNKNOWN]` If the AI forecast is wrong, who is accountable?
- Why does the current report take four hours? Could the form be simplified first?
- What does "forecast error" mean to a sales manager?
- Why are 50 managers enough to represent everyone?
- What business result comes from the three hours saved?

### 5. Operator

| Priority | Action | owner | time | deliverable | Dependency | success |
|---|---|---|---|---|---|---|
| P0 | Align the error metric and baseline | Data lead | T+2 | One-page metric definition | Historical data | Decision-maker signs off |
| P0 | Complete initial privacy review | Privacy lead | T+3 | Risk list and decision | Data-flow diagram | No blocker, or approved mitigation plan |
| P1 | Analyze missing-field distribution | Data analyst | T+3 | Region/industry heat map | Raw data | Every high-missingness segment identified |
| P1 | Define adoption and exit criteria | Pilot lead | T+5 | Pilot charter | Metric definition | Explicit go / stop thresholds |

## Round 2: cross-critiques

### Contrarian reviews

| Target lens | Strongest valid point | Gap or blind spot | Concrete improvement |
|---|---|---|---|
| Interrogator | Exposes the unverified error definition | Does not rank fatal assumptions | Order questions by ability to block launch |
| Opportunist | Data-complete regions reduce first-round risk | Could hide the broader data problem | Preserve a representative validation sample |
| Outsider | Accountability directly affects adoption | No early warning signal | Monitor override rate and complaints |
| Operator | Privacy and metrics are P0 | No pause mechanism | Add automatic stop conditions to the charter |

### Interrogator reviews

| Target lens | Strongest valid point | Gap or blind spot | Concrete improvement |
|---|---|---|---|
| Contrarian | Missingness may be systematically concentrated | Likelihood lacks evidence | Run distribution analysis first |
| Opportunist | A regional test is inexpensive | Assumes the small sample generalizes | Predefine the boundary of generalization |
| Outsider | Questions whether the old process should be simplified first | Does not compare alternatives | Add a process-simplification control group |
| Operator | Actions have owners and acceptance criteria | T+3 privacy timing is unverified | Confirm the review service-level agreement |

### Opportunist reviews

| Target lens | Strongest valid point | Gap or blind spot | Concrete improvement |
|---|---|---|---|
| Contrarian | Dual processing can erase time savings | Treats it only as a risk | Turn review corrections into training feedback |
| Interrogator | Tests economic value | Does not define expansion conditions | Add an ROI threshold for scale-up |
| Outsider | Asks where saved time goes | Does not design a test | Track how managers reallocate saved time |
| Operator | Data-governance work is concrete | Does not count governance as value | Include missingness reduction in pilot benefits |

### Outsider reviews

| Target lens | Strongest valid point | Gap or blind spot | Concrete improvement |
|---|---|---|---|
| Contrarian | Manager distrust is easy to understand | "Segment bias" is still jargon | Explain it with one regional example |
| Interrogator | Accountability for errors is decisive | "Power analysis" is opaque | Explain how much data makes the result credible |
| Opportunist | Starting small makes common sense | Prediction ranges are unexplained | Say "show the likely range" |
| Operator | Every action has a person, time, and result | Final approval owner is unclear | Add the named approving role |

### Operator reviews

| Target lens | Strongest valid point | Gap or blind spot | Concrete improvement |
|---|---|---|---|
| Contrarian | Provides monitorable failure signals | Not every mitigation is scheduled | Convert each into a P0 or P1 task |
| Interrogator | Questions form a validation backlog | No owner per unknown | Assign an owner to every open assumption |
| Opportunist | Minimum experiments reduce investment | Success thresholds are incomplete | Define adoption and error gates |
| Outsider | Questions can sharpen the presentation opening | No deliverable | Turn them into an FAQ and accountability matrix |

## Round 3: chair verdict

### 1. Top 3 findings

| Finding | Why it matters | Evidence status | Source role |
|---|---|---|---|
| The error definition is not locked | The claimed 18% to 12% improvement may not be comparable | `[UNKNOWN]` | Interrogator, Operator |
| Missing data may create systematic bias | It can directly damage accuracy and trust | `[INFERENCE]` | Contrarian, Interrogator |
| Replacing the old workflow determines the time-saving benefit | Dual processing can erase the three-hour target | `[INFERENCE]` | Contrarian, Outsider |

### 2. Biggest risk

Missing industry fields cluster in critical regions → forecasts become biased → managers stop using the output. Impact: High. Likelihood: Medium. Confidence: Medium. Earliest warning: segment error rises with missingness. Mitigation: produce a missingness heat map and set segment-level stop thresholds before launch.

### 3. Biggest opportunity

Use the pilot as a data-governance experiment: prove value first in data-complete regions, then use the missingness dashboard to improve overall quality. Prerequisite: a named field owner. Minimum experiment: ten managers for two weeks. Upside: a reusable governance mechanism. Downside: early results may not generalize.

### 4. Improvements needed

| Priority | Change | Why | Acceptance criterion |
|---|---|---|---|
| P0 | Lock the error definition and baseline | The core benefit is not yet comparable | Decision-maker approves the same data, period, and formula |
| P0 | Complete the privacy review | It can block the pilot outright | No blocker, or an approved mitigation plan |
| P1 | Add a process-simplification control group | Separate AI value from workflow change | AI and simplified-process groups can be compared |

### 5. Final recommendation

Conditionally approve the pilot only after the metric definition, initial privacy review, and missing-data distribution analysis pass their P0 gates.

- Reasons: the goals are measurable; the major unknowns can be closed cheaply; data governance creates additional value.
- Strongest reservation: success in data-complete regions does not prove full-scale readiness.
- Next three actions: lock metrics by T+2; complete privacy review and missingness heat map by T+3; sign a pilot charter with go / stop thresholds by T+5.
