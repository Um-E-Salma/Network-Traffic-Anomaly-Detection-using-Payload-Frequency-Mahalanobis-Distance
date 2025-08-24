# Network Traffic Anomaly Detection using Payload Frequency & Mahalanobis Distance

This project analyzes **network traffic payloads** from `.pcap` files to detect anomalies such as attacks.  
It extracts ASCII frequency distributions from packet payloads and applies **Mahalanobis distance-based classification** to separate normal and malicious traffic.  

The implementation supports both **HTTP** and **DNS** traffic, with configurable smoothing factors and thresholds for classification.

---

## Features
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

2. **Create virtual environment**
   ```bash
   python -m venv new_env
   neew_env/Scripts/Activate  # To activate environment

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt

## Usage
**Training & Testing**

Run the wrapper script:

```bash
python wrapper.py
````

---

## Changing Protocol (DNS/HTTP)

Inside `wrapper.py`, update the protocol:

```python
training_protocol = "HTTP"  # or "DNS"
```

---

## Example Output

```text
Working with protocol: HTTP : in training data.
Training the Model
Testing the Model
Total Number of testing samples: 200
Percentage of True positives: 92.5
--------------------------------------
Analysing attack data...
Calculated distance of 1570.32 is greater than the threshold of 1000. Doesn't fit the model.
Total number of True Negatives: 95.0
Total number of False Positives: 5.0
```

---

## Notes

* Place your `.pcap` training data inside the `data/` folder.
* Attack payloads (`.bin` or `.pcap`) can be tested by providing them as **command-line arguments**.

Example:

```bash
python wrapper.py attack_payload.bin
```

---

```


