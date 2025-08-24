# Network Traffic Anomaly Detection using Payload Frequency & Mahalanobis Distance

This project analyzes **network traffic payloads** from `.pcap` files to detect anomalies such as attacks.  
It extracts ASCII frequency distributions from packet payloads and applies **Mahalanobis distance-based classification** to separate normal and malicious traffic.  

The implementation supports both **HTTP** and **DNS** traffic, with configurable smoothing factors and thresholds for classification.

---

## 🚀 Features
- Read and parse `.pcap` files (DNS/HTTP payloads).
- Extract frequency distributions of ASCII characters.
- Train models on normal payloads.
- Detect anomalies using **Mahalanobis distance**.
- Clustering functions for merging models.
- Attack simulation using custom `.bin` or `.pcap` inputs.

---


---

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Um-E-Salma/network-anomaly-detection.git
   cd network-anomaly-detection

