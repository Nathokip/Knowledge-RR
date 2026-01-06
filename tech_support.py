import time

class Rule:
    def __init__(self, conditions, result, description):
        self.conditions = conditions
        self.result = result
        self.description = description

class ExpertSystem:
    def __init__(self):
        self.rules = []
        self.facts = set()

    def add_rule(self, conditions, result, description):
        self.rules.append(Rule(conditions, result, description))

    # --- CONFLICT RESOLUTION (Specificity) ---
    # We sort rules so that rules with MORE conditions (more specific) are checked first.
    def get_rules_by_specificity(self):
        return sorted(self.rules, key=lambda r: len(r.conditions), reverse=True)

    # ---  FORWARD CHAINING ---
    def forward_chaining(self, initial_facts):
        print("\n[Forward Chaining] Starting...")
        self.facts = set(initial_facts)
        print(f"   Initial Facts: {self.facts}")
        
        inferred = True
        step = 1
        while inferred:
            inferred = False
            for rule in self.get_rules_by_specificity():
                # Check if all conditions of the rule exist in our facts
                if all(cond in self.facts for cond in rule.conditions) and rule.result not in self.facts:
                    print(f"   [Step {step}] Rule Fired: IF {rule.conditions} THEN {rule.result}")
                    print(f"            Reason: {rule.description}")
                    self.facts.add(rule.result)
                    inferred = True
                    step += 1
        
        print(f"[Forward Chaining] Complete. Final Facts: {self.facts}")
        return self.facts

    # --- BACKWARD CHAINING ---
    def backward_chaining(self, goal, user_input_func, depth=0):
        indent = "    " * depth
        print(f"{indent}[Backward Chaining] Goal: Verify '{goal}'")
        
        if goal in self.facts:
            print(f"{indent}   -> Success: '{goal}' is already a fact.")
            return True

        # Find rules that produce this goal
        matching_rules = [r for r in self.get_rules_by_specificity() if r.result == goal]
        
        if not matching_rules:
            # Leaf node: Ask the user if we can't infer it
            print(f"{indent}   -> No rules found. Asking user...")
            if user_input_func(goal):
                print(f"{indent}   -> User confirmed '{goal}'.")
                self.facts.add(goal)
                return True
            else:
                print(f"{indent}   -> User denied '{goal}'.")
                return False

        for rule in matching_rules:
            print(f"{indent}   -> Testing Rule: IF {rule.conditions} THEN {rule.result}")
            all_conditions_met = True
            
            for condition in rule.conditions:
                if not self.backward_chaining(condition, user_input_func, depth + 1):
                    all_conditions_met = False
                    break 
            
            if all_conditions_met:
                print(f"{indent}   -> Rule Match! Added fact: {goal}")
                self.facts.add(goal)
                return True

        return False

# --- MAIN EXECUTION ---
def run_project():
    #  Initialize System
    es = ExpertSystem()
    
    # --- MINIMUM 10 RULES ---
    # --- 15+ UNIQUE FACTS ---
    es.add_rule(["power_light_off", "screen_black"], "power_issue", "No signs of life")
    es.add_rule(["power_issue"], "check_power_cable", "DIAGNOSIS: Check Power Cable")
    es.add_rule(["power_light_on", "screen_black"], "video_issue", "System is on, but no video")
    es.add_rule(["video_issue", "no_beeps"], "check_monitor_cable", "DIAGNOSIS: Check Monitor Cable")
    es.add_rule(["video_issue", "beep_repeated"], "reseat_ram", "DIAGNOSIS: Reseat RAM Sticks")
    es.add_rule(["hard_drive_clicking"], "hdd_failure_imminent", "Mechanical clicking detected")
    es.add_rule(["hdd_failure_imminent", "system_sluggish"], "backup_data", "DIAGNOSIS: Backup Data Immediately")
    es.add_rule(["modem_lights_off"], "restart_router", "DIAGNOSIS: Restart Router")
    es.add_rule(["internet_slow", "cannot_browse"], "network_issue", "Connectivity Problem")
    es.add_rule(["network_issue"], "contact_isp", "DIAGNOSIS: Contact ISP")
    es.add_rule(["time_resets"], "replace_cmos", "DIAGNOSIS: Replace CMOS Battery")
    
    # --- TEST CASES ---
    
    print("=========================================")
    print("TEST CASE A: FORWARD CHAINING")
    print("Scenario: User reports 'power_light_on' and 'screen_black' and 'no_beeps'")
    print("=========================================")
    
    initial_data = ["power_light_on", "screen_black", "no_beeps"]
    results = es.forward_chaining(initial_data)
    
    if "check_monitor_cable" in results:
        print("\n>>> RESULT: SUCCESS (Diagnosed: Check Monitor Cable)")
    else:
        print("\n>>> RESULT: FAIL")

    print("\n\n=========================================")
    print("TEST CASE B: BACKWARD CHAINING")
    print("Scenario: System checks hypothesis 'reseat_ram'")
    print("User answers: Yes to power light, Yes to black screen, Yes to repeated beeps.")
    print("=========================================")
    
    # Reset facts for the new test
    es.facts = set()

    # Mock User Input Function
    def mock_user_input(question):
        # This simulates the user typing 'y' or 'n'
        simulated_answers = {
            "power_light_on": True,
            "screen_black": True,
            "beep_repeated": True
        }
        ans = simulated_answers.get(question, False)
        print(f"     [User Input] Is {question} true? {ans}")
        return ans

    goal = "reseat_ram"
    if es.backward_chaining(goal, mock_user_input):
        print(f"\n>>> RESULT: SUCCESS (Hypothesis '{goal}' Confirmed)")
    else:
        print("\n>>> RESULT: FAIL (Hypothesis Rejected)")

if __name__ == "__main__":
    run_project()