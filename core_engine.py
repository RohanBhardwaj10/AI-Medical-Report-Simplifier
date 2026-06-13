from tools import (
extract_medtest,
analyze_tests
)
from state import AgentState
from llm import explain_report_final

def decide_next_action(state : AgentState)->str:
    '''
    This agent decides what action to take based on current state.
    returns :
        extract
        analyze
        finish
    '''
    if not state["extracted_str"]:
        return "extract"
    elif not state['analyzed_tests']:
        return "analyze"
    elif not state["explanations"]:
        return "explain"
    else:
        return "finish"

def run_agent(state:AgentState):
    while not state['done']:
        action = decide_next_action(state)
        print(f"\n[Decision] → {action}")

        if action == "extract":
            extracted= extract_medtest(state["raw_str"])
            state["extracted_str"]= extracted
            state["current_step"]="extract"
            print(
                f"Extracted {len(extracted)} tests"
            )

        elif action == "analyze":
            analyzed = analyze_tests(
                state["extracted_str"]
            )
            state["analyzed_tests"]=analyzed
            state["current_step"]="analyze"
            print(
                f"Analyzed {len(analyzed)} tests"
            )

        elif action == "explain":
            explanations = explain_report_final(
                state["analyzed_tests"],
                language = state.get("language", "English")
            )
            state["explanations"] = explanations
            state["current_step"] = "explain"
            print(
                f"Generated {len(explanations)} explanations"
            )

        elif action == "finish":

            state["current_step"] = "finish"

            state["done"] = True

            print("Agent Finished")

    return state

