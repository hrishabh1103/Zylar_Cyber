# KAUTILYAM Lite: Technology Stack Deep Dive

This document provides a detailed, conceptual explanation of every technology used within the **KAUTILYAM Lite** ecosystem. It explains what each technology is, how it works under the hood, and precisely *why* it was chosen for building an advanced autonomous cybersecurity system.

---

## 1. Elasticsearch
**What it is:** Elasticsearch is a highly scalable, open-source search and analytics engine built on Apache Lucene. It is designed to store, search, and analyze massive volumes of data quickly and in near real-time.
**How it works:** Instead of storing data as rows and columns like a traditional SQL database, Elasticsearch stores complex data structures as JSON documents. It indexes every single field in these documents automatically using a data structure called an "inverted index," which is what enables its lightning-fast search capabilities.
**Why we use it in KAUTILYAM:** In cybersecurity, systems generate thousands of logs per second (authentication attempts, network pings, file access). Traditional databases choke on this volume. We use Elasticsearch as the backbone of our SIEM (Security Information and Event Management) layer because it allows us to ingest high-velocity simulated attack logs and instantly query them to track threats across massive time-series datasets.

---

## 2. FastAPI (Python)
**What it is:** FastAPI is a modern, fast (high-performance) web framework for building APIs with Python 3.8+ based on standard Python type hints.
**How it works:** It uses Python's `asyncio` capabilities (via Starlette) to handle multiple concurrent requests without blocking the main server thread. It also automatically validates data payloads using Pydantic.
**Why we use it in KAUTILYAM:** When the frontend terminal simulates a continuous 10-port network scan, the server needs to generate logs, index them, and trigger an AI pipeline all at once. Traditional frameworks like Flask would bottleneck and freeze the system. FastAPI's `BackgroundTasks` feature allows KAUTILYAM to immediately accept an attack command from the user, release the HTTP request so the browser UI stays responsive, and perform the heavy analytical processing asynchronously in the background.

---

## 3. The LangGraph / Multi-Agent Pattern
**What it is:** While traditionally AI is thought of as a single "chatbot" prompt, the Multi-Agent Pattern takes complex reasoning and breaks it down into distinct, specialized "agents" that pass data to one another in a graph-like structure (a pipeline).
**How it works:** In KAUTILYAM, we don't dump a raw computer log into an AI and ask "is this bad?". Instead, the data flows like an assembly line:
1. **Analyzer Agent:** Cleans the data.
2. **Anomaly Agent:** Retains "memory" of past IP behavior to detect mathematical deviations (e.g., 5 failed passwords).
3. **Classifier Agent:** Uses deterministic security rules to label the attack (e.g., "Ransomware").
4. **Risk Agent & Mitigation Agent:** Assigns standard numerical risk scores and formulates an exact firewall response.
**Why we use it in KAUTILYAM:** This architecture enforces deterministic reliability. In cybersecurity, you cannot afford "AI hallucinations" incorrectly blocking traffic. By breaking the logic into discrete agents, we guarantee explicit rule-based overrides for critical known threats, making the system highly reliable and auditable.

---

## 4. Ollama & Qwen (Local Large Language Models)
**What it is:** Ollama is an open-source framework designed to run heavy Large Language Models (LLMs) entirely locally on your own machine. "Qwen" is a highly capable, lightweight open-source foundational LLM parameter model.
**How it works:** Ollama spins up a localized API endpoint (`localhost:11434`) that the Python backend can interact with, bypassing the need to send data out to OpenAI or Google cloud servers.
**Why we use it in KAUTILYAM:** Security logs often contain highly sensitive data (IP addresses, proprietary file names, internal topology). Sending this data to a third-party cloud API violates strict corporate data governance. By running Qwen locally via Ollama, KAUTILYAM ensures **100% data privacy** and zero external latency. The LLM acts as a powerful *fallback* classifier when the rule-based Anomaly Agents encounter strange, abstract behavior they haven't explicitly been programmed to catch.

---

## 5. Vanilla JavaScript, HTML5, & CSS3
**What it is:** The foundational, zero-dependency languages of the web browser. HTML creates the structure, CSS dictates the styling (creating the modern glassmorphism UI), and JavaScript commands the real-time logic.
**How it works:** The custom JavaScript utilizes `fetch()` API polling and the DOM (Document Object Model) API to directly inject HTML Table Rows when new intelligence reports arrive.
**Why we use it in KAUTILYAM:** While modern reactive frameworks (like React or Vue) are powerful, they introduce a massive dependency chain (NPM modules, virtual DOM overhead, build steps). For a high-speed, lightweight cybersecurity dashboard that simply needs to append tabular data and handle basic terminal input, vanilla JS affords the absolute maximum performance and lowest footprint possible. The custom CSS guarantees complete control over the hacker-aesthetic and responsive transition animations.
