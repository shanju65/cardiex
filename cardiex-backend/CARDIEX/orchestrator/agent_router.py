from typing import Dict, Any, List

from agents.risk_agent import RiskAgent
from agents.triage_agent import TriageAgent
from agents.anomaly_agent import AnomalyAgent
from agents.llm_agent import LLMAgent

class AgentOrchestrator:
    """
    Central router that controls the instantiation and pipeline logic 
    across all individual Agent sub-systems.
    """
    
    def __init__(self):
        self.risk_agent = RiskAgent()
        self.triage_agent = TriageAgent()
        self.anomaly_agent = AnomalyAgent()
        self.llm_agent = LLMAgent()

    def run_health_assessment(self, profile_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Flow 1: User submits health data -> Risk Agent calculates score
        """
        result = self.risk_agent.assess(profile_data)
        return result

    def run_symptom_triage(self, symptoms: List[str], risk_context: str = "Low Risk") -> Dict[str, Any]:
        """
        Flow 2: User submits symptoms -> Triage Agent analyzes urgency contextually
        """
        result = self.triage_agent.analyze(symptoms, risk_context=risk_context)
        return result

    def run_anomaly_detection(self, historical_logs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Flow 3: System checks historical logs sequentially -> Anomaly Agent detects patterns
        """
        result = self.anomaly_agent.detect(historical_logs)
        return result

    def run_ai_chat(self, user_query: str, user_context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Flow 4: Conversational input -> LLM processes -> Potentially routes to Triage if needed
        """
        llm_response = self.llm_agent.process_query(user_query, user_context)
        
        # Cross-agent routing: If the LLM detects dangerous keywords in plain text, 
        # auto-trigger the triage agent and override the output.
        if llm_response.get("requires_triage"):
            # Extract basic keywords to feed into triage
            words = user_query.lower().split()
            potential_symptoms = [w for w in words if len(w) > 3] # Simplistic mock extraction
            
            # Use Triage Agent
            triage_result = self.run_symptom_triage(potential_symptoms, user_context.get("risk_category", "High Risk"))
            
            # Merge context
            llm_response["answer"] = f"CRITICAL RESPONSE OVERRIDE: {triage_result['message']} Action Required: {triage_result['action']}"
            llm_response["triage_data"] = triage_result

        return llm_response
