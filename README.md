# AI Video Shot Planner

A lightweight Python command-line tool for planning short-form generative video projects. Convert a shot list into a timed storyboard with reusable character and visual references, then export production-ready CSV and Markdown.

## Why this project exists

A 60-second AI video can be composed of four 15-second generations. Consistent descriptions of characters, locations and visual style help keep the shots coherent. This tool helps organize that workflow before generating footage.

## Run
Python 3.10+; no external dependencies.

```bash
python planner.py examples/episode.json --output output
python -m unittest -v
```

The tool validates the specified total duration, positive shot durations, unique shot IDs, and reference descriptions. Outputs include a shot-by-shot prompt sheet and CSV timeline.

## Scope
Planning only: it does not generate video or call a paid AI service. The example is fictional and the code is an AI-assisted portfolio starter intended for learning and customization.
