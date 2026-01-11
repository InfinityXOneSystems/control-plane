from flask import Flask, request, jsonify
from orchestration.main import Orchestrator
from mcp.main import MCPServer
from omni.main import OmniGateway

app = Flask(__name__)
omni_gateway = OmniGateway(app)
app = omni_gateway.secure_app()
orchestrator = Orchestrator()
mcp_server = MCPServer(orchestrator)

@app.route("/register_agent", methods=["POST"])
def register_agent():
    agent_id = request.json.get("agent_id")
    agent_info = request.json.get("agent_info")
    result = orchestrator.register_agent(agent_id, agent_info)
    return jsonify(result)

@app.route("/register_service", methods=["POST"])
def register_service():
    service_id = request.json.get("service_id")
    service_info = request.json.get("service_info")
    result = orchestrator.register_service(service_id, service_info)
    return jsonify(result)

@app.route("/orchestrate_task", methods=["POST"])
def orchestrate_task():
    task_description = request.json.get("task_description")
    result = orchestrator.orchestrate_task(task_description)
    return jsonify(result)

@app.route("/mcp", methods=["POST"])
def mcp_request():
    request_data = request.json
    result = mcp_server.handle_request(request_data)
    return jsonify(result)

@app.route("/ollama_completion", methods=["POST"])
def ollama_completion():
    prompt = request.json.get("prompt")
    completion = orchestrator.get_ollama_completion(prompt)
    return jsonify({"completion": completion})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
