# Mini-Project 4.2: Rule-Based Expert System
**Domain:** Tech Support (Computer Hardware Troubleshooting)

---

## 1. Project Overview

### 1.1 Objective
The objective of this project is to design and implement a rule-based expert system capable of diagnosing common computer hardware issues. The system mimics a human technician by accepting user-observed symptoms and applying logical rules to deduce the root cause and recommend solutions.

### 1.2 Scope
The system focuses on four critical hardware subsystems:
1.  **Power Systems:** Power Supply Unit (PSU) and cabling.
2.  **Video/Display:** Monitor, cables, and Graphics Cards (GPU).
3.  **Storage:** Hard Disk Drive (HDD) mechanical failures.
4.  **Network:** Connectivity and Router issues.

---

## 2. Knowledge Base Design

The knowledge base is constructed using a set of atomic **Facts** and logical **Rules**.

### 2.1 Facts (Symptoms & States)
The system utilizes over **20 unique facts**, categorized as follows:

* **User Observables (Inputs):**
    * `power_light_on`, `power_light_off`
    * `screen_black`, `screen_frozen`
    * `fan_noisy`, `fan_silent`
    * `beep_repeated`, `no_beeps`
    * `hard_drive_clicking`, `system_sluggish`
    * `modem_lights_off`, `internet_slow`, `cannot_browse`
    * `time_resets`

* **Intermediate Inferences:**
    * `power_issue` (deduced from no lights/fan)
    * `video_issue` (deduced from power on + black screen)
    * `network_issue` (deduced from slow net + browsing error)
    * `hdd_failure_imminent` (deduced from clicking)

* **Goals (Diagnoses/Actions):**
    * `check_power_cable`
    * `check_monitor_cable`
    * `reseat_ram`
    * `backup_data`
    * `restart_router`
    * `contact_isp`
    * `replace_cmos`

### 2.2 Rules (Logic)
The system implements **10+ rules** to drive the inference engine.

| Rule ID | IF Conditions (LHS) | THEN Conclusion (RHS) |
| :--- | :--- | :--- |
| **R1** | `power_light_off` AND `screen_black` | `power_issue` |
| **R2** | `power_issue` | `check_power_cable` |
| **R3** | `power_light_on` AND `screen_black` | `video_issue` |
| **R4** | `video_issue` AND `no_beeps` | `check_monitor_cable` |
| **R5** | `video_issue` AND `beep_repeated` | `reseat_ram` |
| **R6** | `hard_drive_clicking` | `hdd_failure_imminent` |
| **R7** | `hdd_failure_imminent` AND `system_sluggish` | `backup_data` |
| **R8** | `modem_lights_off` | `restart_router` |
| **R9** | `internet_slow` AND `cannot_browse` | `network_issue` |
| **R10** | `network_issue` | `contact_isp` |
| **R11** | `time_resets` | `replace_cmos` |

---

## 3. Implementation Details

### 3.1 Inference Engine Algorithms
The system implements both standard chaining methods required for expert systems:

1.  **Forward Chaining (Data-Driven):**
    * **Usage:** Used when the user presents a set of symptoms (e.g., "Screen is black and power is on").
    * **Logic:** The engine iterates through the rule base. If the conditions of a rule matches the known facts, the rule "fires," and the result is added to the fact base. This repeats until no new facts are derived.

2.  **Backward Chaining (Goal-Driven):**
    * **Usage:** Used to verify a specific hypothesis (e.g., "Is the RAM faulty?").
    * **Logic:** The engine starts with a goal. It searches for rules that conclude that goal. The conditions of those rules become sub-goals. The system recurses until the sub-goals are met by known facts or by querying the user.

### 3.2 Conflict Resolution Strategy
To handle situations where multiple rules might apply, the system uses the **Specificity Strategy (Longest Matching)**.

* **Definition:** Rules with a higher number of conditions are prioritized over rules with fewer conditions.
* **Justification:** In technical troubleshooting, a specific symptom combination (e.g., "Video Issue" + "Beeps") points to a more precise root cause (RAM) than a general symptom ("Video Issue"). This strategy prevents general rules from masking specific hardware faults.

---

## 4. Test Cases

### Test Case A: Forward Chaining (Monitor Diagnosis)
* **Scenario:** A user reports the computer is ON, but the screen is BLACK. There are NO beeps.
* **Input Facts:** `['power_light_on', 'screen_black', 'no_beeps']`
* **Execution Trace:**
    1.  Engine checks rules. Rule R3 matches (`power_light_on` + `screen_black`).
    2.  **Inference:** `video_issue` added to facts.
    3.  Engine checks rules again. Rule R4 matches (`video_issue` + `no_beeps`).
    4.  **Inference:** `check_monitor_cable` added to facts.
* **Final Output:** `check_monitor_cable` (Success).

### Test Case B: Backward Chaining (RAM Diagnosis)
* **Hypothesis:** `reseat_ram`
* **Execution Trace:**
    1.  **Goal:** Verify `reseat_ram`.
    2.  **Match:** Found Rule R5 (Requires: `video_issue`, `beep_repeated`).
    3.  **Sub-Goal 1:** Verify `video_issue`.
        * Found Rule R3 (Requires: `power_light_on`, `screen_black`).
        * **Query User:** "Is power light on?" -> User: `YES`.
        * **Query User:** "Is screen black?" -> User: `YES`.
        * Result: `video_issue` is TRUE.
    4.  **Sub-Goal 2:** Verify `beep_repeated`.
        * **Query User:** "Is beep repeated?" -> User: `YES`.
    5.  All conditions met.
* **Final Output:** Hypothesis Confirmed.

---

## 5. Source Code

// Found in tech_support.py attached