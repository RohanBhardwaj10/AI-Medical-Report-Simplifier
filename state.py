from typing import TypedDict, List , Dict , Any

class AgentState(TypedDict):
    raw_str:str
    extracted_str:List[Dict[str,Any]]
    analyzed_tests: List[Dict[str, Any]]
    explanations: List[Dict[str, Any]]
    current_step:str
    done:bool
    language:str