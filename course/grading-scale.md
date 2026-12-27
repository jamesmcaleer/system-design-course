# Grading scale

How each skill is rated in every lab. 1–2 is below the bar, 3–4 is above it. Expect only what the course has taught so far.

## 1. Finding the hard part

The hard part is the one problem that makes the lab difficult.

| Rating | What it looks like |
|---|---|
| **1** | Doesn't identify a hard part, or names something unrelated to the targets |
| **2** | Names the general area but not the specific problem, or treats every problem as equally important |
| **3** | States the specific problem, ties it to a target, and focuses the design on it |
| **4** | Also shows with numbers why it's hard, and why the simpler approach fails |

## 2. Choosing and justifying patterns

Main choices are the few that decide whether the design meets its targets. Smaller choices don't need a justification.

| Rating | What it looks like |
|---|---|
| **1** | Choices have no reasons, or a main choice doesn't address the problem it's there for |
| **2** | Choices are reasonable, but the reasons are generic, the alternatives aren't realistic, or the design includes a major part it doesn't need |
| **3** | Each main choice is tied to a target, compared with a realistic alternative, and states what it gives up. Nothing major is unnecessary |
| **4** | Also says what would change the decision, and explains what was deliberately left out |

## 3. Handling failure

Knowingly accepting a failure, with a reason, counts as handling it.

| Rating | What it looks like |
|---|---|
| **1** | Failure isn't addressed, or a likely failure takes down the whole system and the doc doesn't notice |
| **2** | Names likely failures, but the responses are vague or miss a main part of the system |
| **3** | For each main part, says what happens when it dies or slows down, what the user sees, and how the design limits the damage |
| **4** | Also covers what the response itself can cause, and how the system recovers afterward |

## 4. Design document and planning

Judge the submitted doc. Clarifying questions during the build, and small missing details, don't lower the rating.

| Rating | What it looks like |
|---|---|
| **1** | A major part of the system is missing from the doc, or the doc contradicts itself or what was built |
| **2** | The overall shape is clear, but important behavior is missing, or decisions made during the build never made it into the doc |
| **3** | An engineer who wasn't there could build the same design from it, with some clarifying questions. The doc matches the system, and every target has a planned test |
| **4** | Also easy to follow: the main flows are traced step by step, the capacity math supports the resource limits, and important changes made along the way are explained |

## 5. Measuring and learning from results

A mismatch means a real difference, not normal variation between runs.

| Rating | What it looks like |
|---|---|
| **1** | Targets weren't measured, or the reported results don't match what the tests show |
| **2** | Every target was measured, but the results are only listed: missed or odd numbers go unexplained, or the conclusions go beyond the data |
| **3** | Every target was tested under the planned load, with a baseline run. The doc explains what limited the system, using evidence, and separates what was measured from what's a guess |
| **4** | Also compares results with what was expected, explains the differences, and backs up at least one explanation with a follow-up test |
