<h1 align="center">AI On-Call Engineer · Kezekshi</h1>

<p align="center">
  <b>SFT6212 · Design Patterns — Refactoring AI On-Call Engineer</b><br>
  Factory Method · Facade · Strategy
</p>

<p align="center">
  <a href="https://www.youtube.com/watch?v=ebTRjlwUkDM"><img alt="Watch the defence video on YouTube" src="https://img.shields.io/badge/%E2%96%B6%20WATCH%20THE%20DEFENCE%20VIDEO-YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white" height="40"></a>
</p>

<p align="center">
  <a href="https://github.com/karriri/ai-oncall-engineer/tree/main/src/ml"><img alt="Python" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white"></a>
  <img alt="AWS" src="https://img.shields.io/badge/AWS-Lambda%20%C2%B7%20CloudWatch%20%C2%B7%20EventBridge-FF9900?logo=amazonwebservices&logoColor=white">
  <img alt="ONNX" src="https://img.shields.io/badge/ONNX-Runtime-005CED?logo=onnx&logoColor=white">
  <a href="https://d10v0po2fhhsv0.cloudfront.net"><img alt="Live demo" src="https://img.shields.io/badge/Live-demo-22c55e"></a>
</p>

Kezekshi is an AI on-call engineer for cloud applications. When a CloudWatch alarm fires, it collects logs and metrics, explains the incident with rules, ONNX models (forecast, cause, anomaly) and a small LLM, and sends the report to Telegram, e-mail and the web dashboard. In this project we refactored the ML and LLM modules with three design patterns, one from each category, and verified that the behaviour did not change.

## 🎬 Exam video presentation (YouTube)

Watch our project defence, including the system demo and the implementation of the three design patterns.

▶️ **[Watch the project defence on YouTube](https://www.youtube.com/watch?v=ebTRjlwUkDM)**

<p align="center">
  <a href="https://www.youtube.com/watch?v=ebTRjlwUkDM">
    <img src="video/cover.jpg" alt="Refactoring AI On-Call Engineer: project defence video" width="760">
  </a>
</p>

## 📄 Defence materials

| Material | File |
|---|---|
| 🎬 Defence video | [Watch on YouTube](https://www.youtube.com/watch?v=ebTRjlwUkDM) |
| Presentation (PDF, 13 slides) | [Refactoring_AI_On-Call_Engineer_Presentation.pdf](defence/Refactoring_AI_On-Call_Engineer_Presentation.pdf) |
| Project report (DOCX) | [AI_On-Call_Engineer_Refactoring_Report.docx](defence/AI_On-Call_Engineer_Refactoring_Report.docx) |

## 🧩 Design patterns in the code

| Category | Pattern | Where | Pull request |
|---|---|---|---|
| Creational | Factory Method | [`src/ml/handler.py`](src/ml/handler.py): `TaskProcessorFactory` and three concrete factories | #2 |
| Structural | Facade | [`src/ml/pipeline.py`](src/ml/pipeline.py): `ModelPipeline` over the ONNX subsystem | #3 |
| Behavioral | Strategy | [`src/ml/strategies/`](src/ml/strategies): `MLStrategy`, `ForecastStrategy`, `CauseStrategy`, `AnomalyStrategy` | #1 |
| Refactoring | Extract Module | [`src/llm/validation.py`](src/llm/validation.py): `valid()` and `clean()` | #1 |

## 👥 Team

Selimova Karina · Ryabinina Diana · Shyngysbayeva Ayaulym — group SIS-2412-CS<br>
Instructor: Baimuratov Olimjon · IITU, Department of Cybersecurity · Almaty, 2026

---

## Idea

A demo web app runs on AWS. When something breaks (high CPU, many HTTP 500 errors), a CloudWatch alarm starts the system. A Lambda function collects the recent logs and metrics, sends them to the Gemini API, and gets back a short incident report: what happened, the likely root cause, and what to do. The report is saved and sent by email.

## Architecture

```
EC2 demo app -> CloudWatch (logs, metrics, alarm) -> EventBridge -> Lambda + Gemini
                                                                      |
                                                  DynamoDB (history) + S3 (reports) + SNS (email)
```

More details: [docs/architecture.md](docs/architecture.md)

## AWS services

EC2, VPC and Security Groups, CloudWatch, EventBridge, Lambda, DynamoDB, S3, SNS, IAM, SSM Parameter Store

## Repository structure

```
terraform/   infrastructure as code (bootstrap/ for the state bucket, envs/)
src/         Lambda code and the demo app
scripts/     demo-up.sh and demo-down.sh
docs/        architecture and setup guide
```

## Status

- [x] Idea and architecture design
- [x] Network and EC2 (Terraform)
- [ ] CloudWatch alarms and EventBridge
- [ ] Lambda + Gemini integration
- [ ] DynamoDB (table created), S3 and SNS
- [ ] Dashboard
- [ ] Cost analysis and final documentation

## Quick start

See [docs/setup-guide.md](docs/setup-guide.md).

## Cost

The project is designed to stay inside the AWS free tier. The whole stack can be created and destroyed with Terraform.
