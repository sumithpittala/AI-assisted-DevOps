from flask import Flask, request, jsonify
import requests
from kubernetes import client, config
import json

app = Flask(__name__)

# Initialize Kubernetes Client (targets local minikube context)
config.load_kube_config()
apps_v1 = client.AppsV1Api()
core_v1 = client.CoreV1Api()

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.route('/alert', methods=['POST'])
def handle_alert():
    alert_data = request.json
    print("Alert payload intercepted from Alertmanager.")
    
    # Extract targeted pod properties from alert labels
    try:
        alert = alert_data['alerts'][0]
        pod_name = alert['labels'].get('pod')
        namespace = alert['labels'].get('namespace', 'default')
        alert_name = alert['labels'].get('alertname')
        
        if not pod_name:
            return jsonify({"status": "ignored", "reason": "No pod label present"}), 200
            
        print(f"Investigating issue '{alert_name}' in pod '{pod_name}'...")
        
        # Step 1: Extract pod runtime logs via K8s API
        logs = core_v1.read_namespaced_pod_log(name=pod_name, namespace=namespace, tail_lines=30)
        
        # Step 2: Query local Ollama instance for diagnostics
        prompt = f"You are an SRE AI Agent. The alert '{alert_name}' triggered for pod '{pod_name}'. Here are the container logs:\n{logs}\nAnalyze the logs. Identify the root cause and conclude your answer with EXACTLY one phrase: 'REMEDIAL_ACTION: RESTART_DEPLOYMENT' if a restart is needed, or 'REMEDIAL_ACTION: NONE' if it requires manual engineering."
        
        payload = {
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
        
        response = requests.post(OLLAMA_URL, json=payload)
        ai_analysis = response.json().get('response', '')
        print(f"AI Diagnostics Output:\n{ai_analysis}")
        
        # Step 3: Parse AI response and execute remediation loop
        if "REMEDIAL_ACTION: RESTART_DEPLOYMENT" in ai_analysis:
            print(f"AI engine validated automated healing logic. Restarting deployment tracking pod {pod_name}...")
            # For local minikube simulation, we trigger a deletion of the broken pod to force the deployment to self-heal
            core_v1.delete_namespaced_pod(name=pod_name, namespace=namespace)
            return jsonify({"status": "healed", "action": "pod_deleted_for_restart"}), 200
            
        return jsonify({"status": "analyzed", "action": "none_taken"}), 200

    except Exception as e:
        print(f"Error executing healing sequence: {str(e)}")
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)