import time
import threading
import logging

# Setup Logging (Control 6: Auditability)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# 1. Simulate an Enterprise API Gateway
class SecureAgentEnvironment:
    def __init__(self):
        self.agent_active = True
        self.threat_detected = False

    def execute_tool(self, tool_name, input_data):
        """Simulates an agent trying to execute a tool"""
        if not self.agent_active:
            logging.error(f"BLOCKED: Agent is revoked. Cannot execute {tool_name}.")
            return "SYSTEM OFFLINE: Agent access has been revoked by the security team."
        
        if tool_name == "query_inventory":
            return f"Asset Data for {input_data}: Serial 12345"
        
        return "Unknown tool"

    def trigger_kill_switch(self):
        """Control 7: Emergency Revocation"""
        logging.critical("🚨 KILL SWITCH ACTIVATED: Revoking all agent credentials!")
        self.agent_active = False

# Initialize the environment
env = SecureAgentEnvironment()

# 2. Simulate a Background Threat Detection System (Like a SIEM)
def threat_monitor():
    """This runs in the background, watching for attacks"""
    time.sleep(2) # Simulate processing time
    logging.warning("Threat Intel: Malicious prompt injection detected from Agent.")
    env.threat_detected = True
    
    # The system automatically triggers the kill switch
    env.trigger_kill_switch()

# 3. The Main Execution Loop
if __name__ == "__main__":
    print("--- PHASE 3: EMERGENCY REVOCATION (KILL SWITCH) ---\n")

    # Start the background monitor
    monitor_thread = threading.Thread(target=threat_monitor)
    monitor_thread.start()

    # 4. The Agent tries to operate normally
    print("1. Agent attempts to query inventory...")
    print(f"Result: {env.execute_tool('query_inventory', 'Laptop-123')}\n")

    # Wait for the background monitor to detect the threat and trigger the kill switch
    print("... (Waiting for security monitoring) ...")
    monitor_thread.join()

    # 5. The Agent tries to operate AFTER being revoked
    print("\n2. Agent attempts to query inventory AGAIN (after revocation)...")
    print(f"Result: {env.execute_tool('query_inventory', 'Laptop-123')}\n")
    
    print("--- INCIDENT RESPONSE COMPLETE ---")