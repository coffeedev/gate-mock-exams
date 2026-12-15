# GATE 2028 EC mock exam

A static, no-backend practice app for the GATE Electronics & Communication (EC) paper: one HTML page that loads JSON question banks.

- **Study by topic**: 48 topics mapped to the GATE 2027 EC syllabus, with short study notes. 882 original questions, each with instant right/wrong feedback and an explanation in four parts: how to read the question, the concept, worked steps, and the common trap.
- **10 full mock exams**: 65 questions / 100 marks / 3 hours, in the real pattern. General Aptitude is 10 questions (15 marks) and the subject section is 55 questions (85 marks). Questions are MCQ, MSQ or NAT, and only wrong MCQs lose marks (−1/3 or −2/3). The exam has a GATE-style palette, mark for review, an on-screen NAT keypad, a section-wise result and a full review.
- **Past papers**: 451 questions from GATE EC 2016 (sets 1–3), 2018, 2022, 2023 and 2024, shown as printed, with official answer keys and syllabus topic tags. You can practise them with feedback or sit them as timed papers.
- **Progress** (accuracy by subject, weakest topics, mock history) is saved in the browser's localStorage.

## Run it locally

The page loads its data with `fetch`, so it must be served over HTTP. Opening `index.html` directly from disk will not work.

```bash
cd gate2028-ec-mock
python3 -m http.server 8000
# open http://localhost:8000
```

## Publish on GitHub Pages

1. Create a repository and push the contents of this folder to its root.
   ```bash
   git init && git add . && git commit -m "GATE 2028 EC mock exam"
   git branch -M main
   git remote add origin https://github.com/<you>/<repo>.git
   git push -u origin main
   ```
2. On GitHub, go to **Settings → Pages**, set **Source: Deploy from a branch**, choose **Branch: main / (root)**, then save.
3. After a minute the site is live at `https://<you>.github.io/<repo>/`. It works on phones too.

`.nojekyll` is included so GitHub serves the `data/` files as they are.

## Layout

```
index.html            the app (HTML/CSS/JS in one file; KaTeX from cdnjs for maths)
data/topics.json      syllabus map + study notes per topic
data/bank.json        original practice questions with explanations
data/mocks.json       10 full mocks (65 questions each)
data/past.json        past-paper questions: source, topic, type, marks, official key
data/img-<year>.json  past-paper question images (base64 PNG), loaded on demand
build/                Python scripts that generate everything in data/
```

### Question format (bank.json / mocks.json)

```json
{
  "id": "o-n_rc-0", "sec": "net", "topic": "transient", "marks": 1,
  "type": "nat",                       // "mcq" | "msq" | "nat"
  "q": "Question text, maths in $...$ (KaTeX)",
  "opts": ["...", "...", "...", "..."], // mcq/msq only
  "ans": 7.585, "tol": 0.02,          // nat: value ± tolerance; mcq: "B"; msq: "AC"
  "read": "how to read the question", "concept": "...", "steps": ["..."], "trap": "...",
  "src": "Original"
}
```

To add your own questions, append objects in this shape to `data/bank.json`. `sec` and `topic` must be keys from `data/topics.json`.

## Rebuild the data

Requires Python 3.12+ and `pdfplumber` + `Pillow` (`pip install pdfplumber pillow`).

```bash
# 1. crop past-paper questions and read their answer keys (text-layer PDFs only)
for y in 2016 2018 2022 2023 2024; do
  python3 build/extract_past.py GATE-EC-$y-Question-Paper.pdf $y past
done
# 2. generate bank, mocks and past-paper data
python3 build/build.py data past
# 3. pack the past-paper images into data/img-<year>.json
python3 - <<'PY'
import os, json, base64
from collections import defaultdict
packs = defaultdict(dict)
for n in sorted(os.listdir('past/img')):
    packs[n[:4]]['img/' + n] = 'data:image/png;base64,' + base64.b64encode(open('past/img/' + n, 'rb').read()).decode()
for y, d in packs.items():
    json.dump(d, open(f'data/img-{y}.json', 'w'), separators=(',', ':'))
PY
```

The question generators are in `build/*.py`, one file per subject. They are seeded, so a rebuild gives the same questions. Past-paper topic tags are hand-assigned in `build/labels.txt`.

## Known gaps

- The 2015, 2017, 2019, 2020 and 2021 papers are scanned images with no text layer, so they are not included.
- Past-paper questions show the official key and the topic's study notes, but no worked solutions yet.

## Credits

Past-paper questions and answer keys are © the GATE organising institutes (IISc / IITs) and are included for practice, attributed by year. Original questions and code were written for this project.
