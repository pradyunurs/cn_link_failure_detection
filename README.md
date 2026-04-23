# 🔗 Link Failure Detection and Recovery using SDN

---

## 📌 Project Description

This project demonstrates how **Software Defined Networking (SDN)** can be used to detect link failures and automatically recover the network by updating routing paths dynamically.

In traditional networks, routing updates take time and require manual configuration. With SDN, a centralized controller monitors the network and reacts instantly to failures.

---

## 🎯 Objectives

* Detect link failures in real-time
* Update routing dynamically
* Restore connectivity between hosts
* Simulate failure and recovery using Mininet

---

## 🧠 Concept Explanation

### 🔍 Link Failure Detection

A link failure occurs when the connection between two switches goes down.
The SDN controller continuously monitors the topology and detects such failures.

### 🔄 Dynamic Routing

Once a failure is detected:

* The controller recalculates paths
* Updates flow tables in switches
* Redirects traffic through available paths

### 🔁 Recovery

After updating routing rules:

* Network communication is restored
* Data packets reach the destination again

---

## 🛠 Technologies Used

* Python
* Mininet (Network Emulator)
* Ryu Controller (SDN Controller)

##

---

## ⚙️ Installation & Setup

### 1️⃣ Install Required Tools

```bash
sudo apt update
sudo apt install mininet python3-pip -y
pip3 install ryu
```

---

## 🚀 Running the Project

### ▶️ Step 1: Start the Controller

```bash
ryu-manager controller.py
```

👉 This starts the SDN controller which manages routing decisions.

---

### ▶️ Step 2: Run the Network Topology

```bash
sudo mn --custom topology.py --topo mytopo --controller remote
```

👉 This creates:

* 2 switches (s1, s2)
* 2 hosts (h1, h2)

---

### ▶️ Step 3: Test Network Connectivity

Inside Mininet:

```bash
pingall
```

✅ Expected Output:

```
0% packet loss
```

✔️ This confirms the network is working correctly.

---

### ▶️ Step 4: Simulate Link Failure

#### Method 1:

```bash
python3 failure_simulation.py
```

#### Method 2 (Manual):

```bash
link s1 s2 down
```

👉 This breaks the connection between switches.

---

### ▶️ Step 5: Observe Failure

* Ping will fail
* Packet loss will occur
* Controller logs will show detection

---

### ▶️ Step 6: Recover the Network

```bash
link s1 s2 up
```

👉 Network connectivity is restored.

---

## 📸 Output Screenshots (WITH EXPLANATION)

---

### 🖥️ 1. Initial Network Topology

### ✔️ Explanation:

* Shows the network before failure
* Hosts (h1, h2) are connected through switches
* All links are active
* Ping between hosts is successful
![NETWORK_TOPOLOGY](screenshots/topology.jpeg)
---

### ⚠️ 2. Link Failure Occurrence

### ✔️ Explanation:

* Link between switches is disconnected
* Communication between hosts is interrupted
* Packet loss is observed
* Controller detects topology change
![LINK_FAILURE](screenshots/failure.jpeg)
---

### 🔄 3. Network Recovery

### ✔️ Explanation:

* Link is restored OR alternate routing applied
* Controller updates flow rules
* Communication resumes
* Ping becomes successful again
![NETWORK_RECOVERY](screenshots/recovery.jpeg)
---

## 📊 Result Analysis

| Condition      | Output                |
| -------------- | --------------------- |
| Normal Network | Ping successful       |
| Link Failure   | Packet loss (failure) |
| After Recovery | Ping restored         |

---

## ⚙️ Features

* Real-time failure detection
* Dynamic route updates
* Automatic recovery
* SDN-based centralized control

---

## 📚 Conclusion

This project proves that SDN can:

* Detect failures instantly
* Adapt network behavior dynamically
* Reduce downtime significantly

##

---
