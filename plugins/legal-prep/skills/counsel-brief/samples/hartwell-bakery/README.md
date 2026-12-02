# Sample: Hartwell Bakery

An invented business, built to show what the skill produces. Every name, date, contract and finding here is made up. This is AI preparation, not legal advice.

| Path | What it is |
| --- | --- |
| `hartwell-bakery.json` | The one data file the lead agent writes. Every document is built from it. |
| `research/auto-renewal.md` | The agent-written research note that file `08` wraps. |
| `package/` | The built package: `00` to `08` as Word files, plus `manifest.json`. Open these in Word to see the real layout. |

Rebuild it yourself:

```text
python3 scripts/build_package.py samples/hartwell-bakery/hartwell-bakery.json out --work WORKFOLDER
```

`--work` is the folder the skill keeps its run state in; leave it out and the build prints a warning and the cover says the checks gate was not run. The tests rebuild this sample and fail if `package/` drifts from the data file.
