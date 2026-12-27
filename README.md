<div align="center">

<img src="./assets/header.svg" width="100%" alt="Chinmayee Choudhari, AI and data science student, beside an animated desk" />

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-say_hello-6F8763?style=for-the-badge&labelColor=34432F)](https://www.linkedin.com/in/chinmayee-choudhari-3b871533b/)
[![Projects](https://img.shields.io/badge/Projects-explore-9CAF88?style=for-the-badge&labelColor=34432F)](#-things-ive-been-building)
[![Now building](https://img.shields.io/badge/Now_building-CampusPing-B7C4A8?style=for-the-badge&labelColor=34432F)](#-on-my-desk-right-now)

</div>

<img src="./assets/divider.svg" width="100%" alt="" />

## 🌿 A little about me

I’m **Chinmayee Avinash Choudhari**, a third-year B.Tech student in **Artificial Intelligence and Data Science** at **Vishwakarma Institute of Technology, Pune**.

I like knowing how AI actually works: how it’s built, how it got here, and how it survives outside a notebook. So I read, I experiment, and I turn what I learn into projects. Off the keyboard and on it, I’m a creative person with a soft spot for anything aesthetic.

```yaml
learning:     [AI, machine learning, MLOps, the history behind them]
practising:   DSA in Java   # not a "DSA person" yet, working on it
enjoys:       building things that are useful and nice to look at
```

<img src="./assets/divider.svg" width="100%" alt="" />

## 🌱 How I learn

<img src="./assets/learning-loop.svg" width="100%" alt="My learning loop: read, experiment, build, write it down, repeat" />

| Project | What it had me exploring |
|:--|:--|
| Fraud Ring Detection | Graph neural networks and explainable AI |
| TimetablePro | Constraint solving and full-stack design |
| ETAFlow | The MLOps lifecycle, from data versioning to monitoring |
| PCA Studio | The maths under a model, written by hand |
| CampusPing | Responsible LLM use, database security, APIs and scheduled jobs |

**Proof of work in progress:** I keep a [learning log](https://github.com/chinmayeechoudhari/CampusPing/blob/main/LEARNING_LOG.md) of decisions, bugs and fixes while building CampusPing.

**Next on my list:** deploying CampusPing for a real pilot and measuring how well it extracts.

<img src="./assets/divider.svg" width="100%" alt="" />

## 🍃 Things I’ve been building

<sub>Click a project to open it.</sub>

<details>
<summary><b>🕸️ Fraud Ring Detection</b> · finding the network behind the transaction</summary>
<br/>

One suspicious payment is a clue. A group of accounts moving money together is a story. This project treats transactions as a graph that changes over time and uses a **Temporal Graph Attention Network** to look for coordinated fraud, with explanations an investigator can follow.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#E6EBDD','primaryBorderColor':'#6F8763','primaryTextColor':'#34432F','lineColor':'#9CAF88'}}}%%
flowchart LR
    A[Transactions] --> B[Temporal graph] --> C[TGAT model] --> D[Explanation] --> E[Dashboard]
```

`Python` `PyTorch` `FastAPI` `XGBoost baselines` `Gemini`

[**Open the repository**](https://github.com/DakshDhaundiyal/explainable-financial-fraud-ring-detection)

</details>

<details>
<summary><b>🗓️ TimetablePro</b> · timetables without the headache</summary>
<br/>

A scheduling app that generates college timetables with a constraint solver. It has separate views for admins, teachers and students, and keeps track of versions and sessions across a semester.

`React` `FastAPI` `OR-Tools` `SQLAlchemy` `PostgreSQL` `Gemini`

[**Open the repository**](https://github.com/chinmayeechoudhari/TimetablePro-working-)

</details>

<details>
<summary><b>🛵 ETAFlow</b> · how long until the food arrives?</summary>
<br/>

Predicts delivery time at the moment of checkout, using only what is known at that moment. A Random Forest served through FastAPI, with a live-style dispatch dashboard and a full MLOps lifecycle around it.

- Average error of about **6.1 minutes** on held-out data, against 7.4 for a mean-only baseline
- Data versioning, experiment tracking, orchestration, CI/CD, drift checks and monitoring

`scikit-learn` `FastAPI` `DVC` `MLflow` `Airflow` `Docker` `AWS` `Prometheus` `Grafana`

[**Open the repository**](https://github.com/chinmayeechoudhari/ETAFlow-Food-Delivery-Intelligence)

</details>

<details>
<summary><b>🔬 PCA Studio</b> · no black boxes</summary>
<br/>

Principal Component Analysis on images, written from scratch in Python. Upload pictures, train, view eigenfaces, rebuild images with fewer components, spot anomalies and plot everything in 2D.

`Python` `Flask` `Pillow` `HTML, CSS, JavaScript`

[**Open the repository**](https://github.com/chinmayeechoudhari/PCA-PYTHON)

</details>

<img src="./assets/divider.svg" width="100%" alt="" />

## ✨ On my desk right now

### [CampusPing](https://github.com/chinmayeechoudhari/CampusPing)

Important college circulars get buried in group chats. CampusPing turns them into a personal feed that shows each student what to do, by when, **and why it applies to them**, then reminds them on Telegram. AI only drafts; staff approve every notice.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#E6EBDD','primaryBorderColor':'#6F8763','primaryTextColor':'#34432F','lineColor':'#9CAF88'}}}%%
flowchart LR
    A[Circular] --> B[AI draft] --> C[Staff approval] --> D[Personal feed] --> E[Reminder]
```

- [x] Audience matching with clear reasons
- [x] AI extraction with a privacy check and staff review
- [x] PDF reading and an evaluation harness
- [x] Supabase database, login and Row Level Security
- [x] FastAPI backend
- [x] Telegram linking and daily reminders
- [ ] Deployment and published evaluation results

`Python` `Streamlit` `FastAPI` `Supabase` `Gemini` `Pydantic` `GitHub Actions`

## ☕ Practice corner

I’m working through **Data Structures and Algorithms in Java** across three practice repositories. It’s very much in progress, and I’m showing up anyway. [See my Java repos](https://github.com/chinmayeechoudhari?tab=repositories&language=java)

<img src="./assets/divider.svg" width="100%" alt="" />

## 📗 Commit garden

<img src="./assets/heatmap.svg" width="100%" alt="Animated heatmap of my GitHub contributions" />

<img src="./assets/snake.svg" width="100%" alt="Animated snake moving across my contribution grid" />

<img src="./assets/divider.svg" width="100%" alt="" />

## 🧺 My toolkit

<div align="center">

![Skills](https://img.shields.io/badge/Python-E6EBDD?style=flat-square&logo=python&logoColor=34432F)
![Java](https://img.shields.io/badge/Java-E6EBDD?style=flat-square&logo=openjdk&logoColor=34432F)
![JavaScript](https://img.shields.io/badge/JavaScript-E6EBDD?style=flat-square&logo=javascript&logoColor=34432F)
![PyTorch](https://img.shields.io/badge/PyTorch-C9D3BC?style=flat-square&logo=pytorch&logoColor=34432F)
![scikit-learn](https://img.shields.io/badge/scikit--learn-C9D3BC?style=flat-square&logo=scikitlearn&logoColor=34432F)
![FastAPI](https://img.shields.io/badge/FastAPI-B7C4A8?style=flat-square&logo=fastapi&logoColor=34432F)
![React](https://img.shields.io/badge/React-B7C4A8?style=flat-square&logo=react&logoColor=34432F)
![MLflow](https://img.shields.io/badge/MLflow-9CAF88?style=flat-square&logo=mlflow&logoColor=34432F)
![Docker](https://img.shields.io/badge/Docker-9CAF88?style=flat-square&logo=docker&logoColor=34432F)
![Streamlit](https://img.shields.io/badge/Streamlit-B7C4A8?style=flat-square&logo=streamlit&logoColor=34432F)
![Supabase](https://img.shields.io/badge/Supabase-9CAF88?style=flat-square&logo=supabase&logoColor=34432F)

</div>

---

<div align="center">
<i>Still learning, still building, always making it a little prettier.</i> 🌱
</div>
