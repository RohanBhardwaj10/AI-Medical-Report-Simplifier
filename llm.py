import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
llm = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def explain_test_result(test_data:dict,language:str = "English")->str:
    """
       Generate a patient-friendly explanation
       for one test result.
       """
    prompt = f"""
    you are a medical report explainer. 
    explain the following test in simple yet informational language.
    IMPORTANT: Reply ONLY in {language}. Do not use any other language.

    
    test Name: {test_data['test_name']}
    value: {test_data['value']}
    unit: {test_data['unit']}
    status: {test_data['status']}
    
    Rules:
        - use user-friendly simple english language.
        - keep explanation under 200 words .
        - try to give suggestions/advises for the tests 
        - do not diagnose diseases. just predict possibilities of them if there is an issue.
    """
    response = llm.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                'role':'user',
                'content':prompt
            }
        ]
    )
    return response.choices[0].message.content.strip()

def explain_report_final(analyzed_test:list,language:str= "English")->list:
    '''generate full explanations in preferrend language'''
    explanations = []

    for test in analyzed_test:
        explanation = explain_test_result(test,language=language)

        explanations.append(
            {
                "test_name": test["test_name"],
                "explanation": explanation
            }
        )

    return explanations

