# E-Commerce REST API

**Author:** Ronald Jeyi  
**Student number:** 70042
**render:** https://ecommerce-api-rmh4.onrender.com/docs
**github:** https://github.com/RonaldJeyi/ecommerce-api

A cloud-oriented e-commerce REST API built with **FastAPI**. It demonstrates authentication, modular API design, request logging, and lightweight **AI-assisted** threat reporting using a small machine-learning classifier.

---

## Introduction

The service lets clients authenticate, create and list **products** and **orders**, inspect **request logs**, and obtain a **threat report** derived from log patterns. Interactive testing is done through **Swagger UI** (`/docs`).

---

## Tech stack

| Area | Choice |
|------|--------|
| Framework | [FastAPI](https://fastapi.tiangolo.com/) |
| Auth | HTTP Basic (`HTTPBasic` + `Depends`) |
| Password hashing | [Passlib](https://passlib.readthedocs.io/) with **bcrypt** |
| ML | [scikit-learn](https://scikit-learn.org/) `RandomForestClassifier` |

Project layout:

- `app/main.py` — app factory and router wiring  
- `app/auth.py` — `/me`, users, bcrypt verification  
- `app/products.py` — `POST` / `GET` `/products`  
- `app/orders.py` — `POST` / `GET` `/orders`  
- `app/logs.py` — in-memory logs and `GET` `/logs`  
- `app/ai.py` — `GET` `/threat-report` (Random Forest on log-derived features)

---

## Authentication

Authentication uses **HTTP Basic**. FastAPI’s `HTTPBasic` dependency reads `Authorization` credentials; `Depends()` injects that into `/me`.

Flow for `/me`:

1. Read username and password from the request.  
2. Look up the user in the in-memory user store.  
3. Verify the password with Passlib’s `verify()` against the stored **bcrypt** hash.  
4. On success, log the call and return the current user identifier.  
5. On failure, respond with **401 Unauthorized** via `HTTPException`.

---

## Password hashing

Passwords are **never** stored in plain text. They are hashed with **bcrypt** through Passlib’s `CryptContext`. At login, the submitted password is checked with `verify()` against the hash so that leaked storage does not expose raw passwords.

---

## API endpoints

| Method | Path | Purpose |
|--------|------|--------|
| `GET` | `/me` | Authenticate; returns identity when Basic auth is valid |
| `POST`, `GET` | `/products` | Create and list products |
| `POST`, `GET` | `/orders` | Create and list orders |
| `GET` | `/logs` | List recorded requests (endpoint + status) |
| `GET` | `/threat-report` | Classify recent activity as normal or suspicious |

Try the API in the browser: **`http://127.0.0.1:8000/docs`** after starting the server.

---

## Logging

Each logged entry records which **endpoint** was hit and the **HTTP status** returned. Logs live in memory (`app/logs.py`) and power both monitoring-style inspection and the threat report.

---

## AI threat detection

`RandomForestClassifier` is trained on small synthetic examples pairing “traffic shape” (status-related signal and volume) with **normal (0)** vs **suspicious (1)** labels. At runtime, `/threat-report` aggregates **401** / **404** counts and total requests from the log buffer, builds a feature row, runs `predict`, and returns `normal` or `suspicious`. This illustrates plugging a simple ML model into backend observability.

---

## Run locally

From the project root (with a virtual environment activated):

```bash
pip install fastapi uvicorn passlib[bcrypt] scikit-learn
uvicorn app.main:app --reload
```

Open **Swagger UI** at `http://127.0.0.1:8000/docs`.

Demo users (see `app/auth.py`): e.g. username `ronald` with password `secret`.

---

## Testing and results (Swagger UI)

Screenshots are under [`images/`](images/). Paths below match the files in this repository (spaces in filenames are URL-encoded for reliable rendering on GitHub and similar hosts).

**Successful authentication**

![Successful login](images/Screenshot%202026-05-11%20122055.png)

**Failed authentication**

![Failed login](images/Screenshot%202026-05-11%20122202.png)

**Products**

![Products endpoint](images/Screenshot%202026-05-11%20122238.png)

**Orders**

![Orders endpoint](images/Screenshot%202026-05-11%20122453.png)

**Logs**

![Logs output](images/Screenshot%202026-05-11%20122701.png)

**Threat detection**

![Threat report](images/Screenshot%202026-05-11%20122744.png)

**Additional capture**

![Additional Swagger UI capture](images/Screenshot%202026-05-11%20122826.png)

**Overview**

![API overview](images/image.png)

If your assignment expects fixed names such as `login_success.png`, you can rename copies of these files under `images/` and update the markdown links accordingly.

---

## Conclusion

This project shows a compact e-commerce-style backend with **REST** design, **HTTP Basic** auth, **bcrypt** hashing, **request logging**, and a **Random Forest**–based **threat** hint from log statistics—suitable as a base for larger systems and richer persistence.
