from ollama.main import Ollama

class Orchestrator:
    def __init__(self):
        self.agents = {}
        self.services = {}
        self.ollama = Ollama()

    def register_agent(self, agent_id, agent_info):
        self.agents[agent_id] = agent_info
        return {"status": "success", "message": f"Agent {agent_id} registered."}

    def register_service(self, service_id, service_info):
        self.services[service_id] = service_info
        return {"status": "success", "message": f"Service {service_id} registered."}

    def orchestrate_task(self, task_description):
        # This is a placeholder for the actual orchestration logic.
        # In a real implementation, this would involve selecting an agent,
        # assigning the task, and monitoring its execution.
        return {"status": "success", "message": "Task orchestrated successfully."}

    def get_ollama_completion(self, prompt):
        return self.ollama.get_completion(prompt)
