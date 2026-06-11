# How KAUTILYAM Lite Works (A Simple Guide)

This document explains the entire workflow of the **KAUTILYAM Lite** system from start to finish, using simple concepts. You can use this guide to easily explain the flow of the project to your professor or anyone without a deep technical background.

---

## 🌎 The Big Picture
Think of KAUTILYAM as a highly intelligent, multi-layered security team protecting an office building. 
In a normal system, you might just have one guard checking IDs at a door (a simple firewall). In KAUTILYAM, you have an entire team: observers, analysts, detectives, judges, and enforcers working together in milliseconds to catch bad actors.

Here is the exact step-by-step journey of what happens when a cyber attack hits KAUTILYAM.

---

## Step 1: The Intruder Arrives (The Attack)
Everything starts when someone (or something) tries to interact with our network. 

In our project, we simulate this using the **Terminal UI** on our dashboard. For example, if you type `ssh-brute 192.168.1.100 root`, you are pretending to be a hacker trying to aggressively guess the password for our server. 

When you hit `Enter`, the dashboard sends this command to our backend server instantly.

---

## Step 2: Taking Notes (Log Generation & Storage)
As soon as the backend receives the attack command, it creates **Security Logs**. A log is just a digital receipt of an event (e.g., *"At 10:00 AM, IP 192.168.1.100 failed to log in"*).

Because a real hacker might try thousands of passwords a minute, our system needs a massive notebook to write these receipts down quickly. We use **Elasticsearch** as this notebook. Every single receipt is securely filed away in Elasticsearch so we can always look back at the history.

---

## Step 3: The Assembly Line (The AI Agents)
This is the "Brain" of the project. Instead of just blocking someone immediately, the log is placed onto an assembly line. As it moves down the belt, 5 distinct "AI Agents" (specialized computer programs) examine it:

1. **The Log Analyzer (The Receptionist):** 
   * It takes the messy raw log and organizes it. It pulls out exactly who is attacking (the IP address), what they are doing, and when they did it. 
2. **The Anomaly Agent (The Detective):** 
   * This agent has a "memory." It looks at the log and checks its notebook. It might realize, *"Wait, this IP address just failed to log in 10 times in the last 5 seconds!"* or *"This person is opening 5 different random files!"* It slaps a big red "Suspicious" sticker on the log.
3. **The Classifier Agent (The Judge):** 
   * This agent looks at the "Suspicious" sticker and the context. Because there were many failed login attempts, it officially rules: **"This is a Brute Force Attack."** If the agent gets confused and cannot understand the attack, it asks our **Artificial Intelligence Language Model (Qwen/Ollama)** for a second opinion.
4. **The Risk Agent (The Assessor):** 
   * Not all attacks are equally dangerous. A port scan is just someone snooping around (Medium Risk - Score: 60). But Ransomware destroying files is critical (Critical Risk - Score: 95). This agent assigns the official danger score.
5. **The Mitigation Agent (The Bouncer):** 
   * Finally, based on the danger score, this agent decides what to do. If the risk is low, it might just say "Monitor this IP." If the risk is critical, it commands the system to **"Block the IP immediately."**

---

## Step 4: Alerting the Humans (The Dashboard)
Once the log reaches the end of the assembly line, the backend tells the **Frontend web browser** that a decision has been made. 

Because our website is designed to automatically check for updates multiple times a second, it instantly pulls this new information and sliding animations display the attack on the screen. The user (you) sees the attack type, the massive danger score, and the action KAUTILYAM took to stop it, all happening in milliseconds!

---

## 🏆 Summary: Why KAUTILYAM is Special
Traditional security systems only look at single, isolated events and use rigid rules. The KAUTILYAM Multi-Agent pipeline analyzes the *behavior over time* and acts like a highly coordinated team. Because it uses different "Agents" for different tasks, it is incredibly fast, incredibly accurate, and visually stunning to watch in real-time.
