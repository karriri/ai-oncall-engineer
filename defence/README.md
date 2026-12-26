<h1 align="center">🎬 Project Defence: Video, Presentation and Report</h1>

<p align="center">
  <b>SFT6212 · Design Patterns</b><br>
  Factory Method · Facade · Strategy
</p>

<p align="center">
  <a href="https://www.youtube.com/watch?v=ebTRjlwUkDM"><img alt="Watch the defence video on YouTube" src="https://img.shields.io/badge/%E2%96%B6%20WATCH%20THE%20DEFENCE%20VIDEO-YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white" height="40"></a>
</p>

<p align="center"><b>🎬 This folder contains the defence video (YouTube), the presentation and the report.</b><br>Click the cover below to watch the video.</p>

<p align="center">
  <a href="https://www.youtube.com/watch?v=ebTRjlwUkDM">
    <img src="../video/cover.jpg" alt="Project defence video" width="640">
  </a>
</p>

<p align="center">
  ▶️ <b><a href="https://www.youtube.com/watch?v=ebTRjlwUkDM">Watch the project defence on YouTube</a></b>
</p>

## 📄 Materials

| Material | File |
|---|---|
| 🎬 Defence video | [Watch on YouTube](https://www.youtube.com/watch?v=ebTRjlwUkDM) |
| Presentation (PDF, 13 slides) | [Refactoring_AI_On-Call_Engineer_Presentation.pdf](Refactoring_AI_On-Call_Engineer_Presentation.pdf) |
| Project report (DOCX) | [AI_On-Call_Engineer_Refactoring_Report.docx](AI_On-Call_Engineer_Refactoring_Report.docx) |

## 🗂️ Presentation outline

| # | Slide | Content |
|---|---|---|
| 1 | Title | Topic, team, instructor |
| 2 | Kezekshi | What the system does: detects, explains, notifies |
| 3 | Before | Two monolithic `handler.py` files and four design problems |
| 4 | Method | Git history, analysis of PR #1–#3, evaluation, verification |
| 5 | Three categories | Creational, structural and behavioral pattern, one per pull request |
| 6 | Strategy | One class per ML algorithm (PR #1) |
| 7 | Factory Method | Creation separated from routing (PR #2) |
| 8 | Facade | `ModelPipeline` hides the ONNX subsystem (PR #3) |
| 9 | Collaboration | One forecast request, three patterns at work |
| 10 | LLM validation | Extract Module and the deployment defect found |
| 11 | Results | 307 events, 0 differences, complexity 11 → 8 and 16 → 12 |
| 12 | SOLID | Scorecard of the final code |
| 13 | Conclusion | What we achieved and next steps |

## 🧩 Patterns in the code

| Category | Pattern | Where | Pull request |
|---|---|---|---|
| Creational | Factory Method | [`src/ml/handler.py`](../src/ml/handler.py) | #2 |
| Structural | Facade | [`src/ml/pipeline.py`](../src/ml/pipeline.py) | #3 |
| Behavioral | Strategy | [`src/ml/strategies/`](../src/ml/strategies) | #1 |
| Refactoring | Extract Module | [`src/llm/validation.py`](../src/llm/validation.py) | #1 |

## 📊 Key results

- **307** seeded events, **0** differences in ML output after every refactoring step, including the Facade
- Cyclomatic complexity (radon): ML handler **11 → 8**, LLM handler **16 → 12**
- `valid()` gave identical results on **5,000** generated texts
- **1** deployment defect found: `src/llm/Dockerfile` does not copy `validation.py`

## 👥 Team

Selimova Karina · Ryabinina Diana · Shyngysbayeva Ayaulym — group SIS-2412-CS<br>
Instructor: Baimuratov Olimjon · IITU, Department of Cybersecurity · Almaty, 2026

[← Back to the main README](../README.md)
