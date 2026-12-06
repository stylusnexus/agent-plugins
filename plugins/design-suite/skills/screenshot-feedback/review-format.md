# Review format

Write each finding in this format.

| Field | Content |
| --- | --- |
| id | `F1`, `F2` and so on. Keep the id when the finding returns after a re-test. |
| severity | `blocker` (the person cannot finish the task), `important` (the person is slowed or misled), `polish` (taste). |
| type | `bug` (broken or wrong), `clarity` (hard to understand) or `polish`. |
| where | The image name and the place in it, for example `shot-2-login, error line`. |
| what is wrong | One or two sentences. Quote only text that is visible. |
| suggested fix | The smallest change that solves it. |
| not visible | What the image does not show and the finding depends on. Write "None" when nothing is missing. |

## Rules

- List at most 7 findings.
- Give evidence from the image for each finding. A finding with no evidence is a question, not a finding.
- Do not copy private data into a finding. Write "a key is visible in line 4" instead of the key.
- Show disagreement between agents as one line each, with the agent name.

## Example

```text
F2  blocker  bug
Where    shot-2-login, error line
Wrong    the message reads "Error 4021" with no cause or next step
Fix      state the cause in plain words and name one action
Not visible  whether the message changes after a second attempt
```
