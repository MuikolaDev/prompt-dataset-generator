# 🧪 Prompt Dataset Generator

A Python tool designed to programmatically generate large, combinatorial prompt datasets for AI fine-tuning and evaluation using Jinja2 templates.

## 🚀 Overview

Instead of writing hundreds of prompts by hand, this tool takes a base template and computes the Cartesian product of defined variable lists (e.g., Languages × Tasks × Tones). It renders each combination and saves the output in the standard `.jsonl` (JSON Lines) format required by platforms like OpenAI for fine-tuning.

## 🛠️ Tech Stack

- **Python 3.8+**
- **Jinja2** (Templating engine)
- **JSONL** (Data output format)

## 🎨 Aesthetics

Terminal output strictly adheres to a custom ANSI color palette: **Emerald Green** for info, **Amber/Yellow** for warnings/variables, and **Red** for errors. Default blues and purples are explicitly avoided.

## 📦 Installation & Setup

1. Navigate to the project directory:
   ```bash
   cd /Users/muideenkola/Projects/prompt-dataset-generator
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

Run the CLI tool by passing a configuration file and an output destination:

```bash
python3 cli.py --config config/coding_prompts.json --output output/dataset.jsonl
```

You can also limit the number of generated prompts:
```bash
python3 cli.py --config config/coding_prompts.json --output output/dataset.jsonl --limit 50
```

## 📂 Configuration Format

Configurations are simple JSON files containing a `template` string and a dictionary of `variables`.

Example (`config/coding_prompts.json`):
```json
{
  "template": "Write a {{ language }} function that {{ task }}. The code should be {{ tone }} and include {{ requirement }}.",
  "variables": {
    "language": ["Python", "JavaScript", "C++"],
    "task": ["sorts an array", "reverses a string"],
    "tone": ["optimized", "beginner-friendly"],
    "requirement": ["type hints", "comments"]
  }
}
```
This specific configuration would generate `3 × 2 × 2 × 2 = 24` unique prompts.
