AI-Assisted DevOps (AIOps)

This project builds an automated feedback loop where Prometheus detects an issue, Alertmanager triggers an AI agent, and the AI agent executes a fix (like restarting a pod) while keeping you informed via Grafana and a chatbot.

Tech Stack used -
- python
- openAI
- prometheus
- grafana
- alert manager
- kubernetes

Working Model -

Monitoring: Using Prometheus to monitor the Kubernetes cluster. Define an alert rule (e.g., "Alert if Memory > 90%" or "Alert if Pod is in CrashLoopBackOff").

Webhook: Configuring Alertmanager to send a webhook notification to the python AI agent instead of just sending an email.

AI automation: The Python agent receives the alert, queries the logs of the failing pod, and sends them to an LLM (GPT-4 in this case). The prompt asks: "Here are the logs. What is the root cause and the specific command to fix it?".

AI action: If the AI is confident, it uses the Kubernetes API to execute the fix—such as restarting a deployment or clearing a stuck cache.

Human Validation: The agent posts its findings and the action it took to a Grafana Dashboard or a chatbot for you to review.
