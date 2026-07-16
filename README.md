__*Project Title*__

Automated Self-Healing Infrastructure via Local Kubernetes and AI Operations (AIOps)


__Project Overview__

This project implements an automated, closed-loop AIOps workflow designed to handle infrastructure remediation locally without incurring cloud costs. The architecture connects cluster monitoring tools to a locally running Large Language Model (LLM). When an application pod fails or experiences resource saturation, the system automatically intercepts the telemetry, parses the runtime logs, diagnoses the root cause using the local LLM, and applies corrective actions via the Kubernetes API.


__Tech Stack & Architecture Mapping__

To achieve a production-equivalent workflow without cloud expenses, the architecture uses the following components:

Cluster Environment: Minikube (Docker Driver) running a local, single-node Kubernetes cluster.

Telemetry & Observability: Prometheus to scrape metrics and evaluate alert rules.

Alert Routing: Prometheus Alertmanager configured with a custom webhook.

AI Diagnostics Engine: Ollama running an open-source model (e.g., llama3) entirely on local CPU/GPU resources.

Remediation Handler: A local Python script utilizing the official Kubernetes Client API to read logs and orchestrate fixes.


__Core Architecture Workflow__

Detection: A deployment pod fails or misbehaves inside the cluster, triggering a defined rule in Prometheus.

Routing: Alertmanager catches the alert event and forwards a JSON payload via a webhook to the Python handler.

Log Extraction: The Python script receives the payload, identifies the target pod, and calls the Kubernetes API to pull its tail-end error logs.

Local AI Analysis: The script passes the raw logs and error text to the local Ollama LLM endpoint with a structured system prompt asking for a diagnosis and remediation path.

Self-Healing Execution: The script parses the LLM output. If authorized, it calls the Kubernetes API to execute the fix (such as restarting the deployment or clearing a resource binding).


__Mind map of the project__

<img width="638" height="585" alt="image" src="https://github.com/user-attachments/assets/ff20518c-a350-4fdb-a3ff-fae95a709e62" />
