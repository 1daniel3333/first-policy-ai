# advisor_engine.py
import json
import os

def load_agent_prompt():
    agent_path = ".opencode/agents/financial-advisor.md"
    if os.path.exists(agent_path):
        with open(agent_path, "r", encoding="utf-8") as f:
            return f.read()
    return "You are a financial advisor."

def generate_advisor_context(user_state_dict):
    """
    Inject JSON state into the System Prompt for zero-hallucination.
    """
    base_prompt = load_agent_prompt()
    state_json_str = json.dumps(user_state_dict, ensure_ascii=False, indent=2)
    
    injected_prompt = f"""
{base_prompt}

====================================================================
【目前使用者的真實財務水庫狀態 (由 Python 引擎精準計算，請依據此數據對話)】
{state_json_str}
====================================================================
"""
    return injected_prompt

if __name__ == "__main__":
    dummy_state = {
        "user_profile": { "age": 28, "monthly_income": 50000 },
        "water_basins": { "lifestyle_60": 32000, "investment_30": 12000, "savings_10": 6000 },
        "emergency_fund": { "current": 100000, "target_4_months": 200000, "gap": 100000 },
        "insurance_gap": { "has_term_life": False, "has_disability_alt": True, "coverage_gap": "高" },
        "fire_status": { "coast_fire_achieved": False, "current_net_worth": 300000 }
    }
    context = generate_advisor_context(dummy_state)
    print("Generated Injected Prompt Context (Test):")
    print(context[:400] + "\n...\n" + context[-300:])
