import re

def extract_medtest(raw_txt:str):
    """
       Extract structured test information
       from report text.

       Example input:

       Hemoglobin 10.5 g/dL 13-17

       Example output:

       {
           "test_name": "Hemoglobin",
           "value": 10.5,
           "unit": "g/dL",
           "normal_range": (13,17)
       }
       """
    extracted_test=[]
    lines = raw_txt.splitlines()
    for line in lines:
        line = line.strip()

        if not line:
            continue
        pattern = (
            r"(.+?)\s*:?\s+"  
            r"([\d.]+)\s+"  
            r"([A-Za-z/%µg]+)\s*"  
            r"\(?([\d.]+)\s*[-\u2013]\s*([\d.]+)\)?"
        )
        match=re.search(pattern,line)
        if match:

            test_name = match.group(1).strip().rstrip("-").strip()

            value = float(match.group(2))

            unit = match.group(3)

            low = float(match.group(4))
            high = float(match.group(5))
            extracted_test.append(
                {
                    "test_name": test_name,
                    "value": value,
                    "unit": unit,
                    "normal_range": (low, high)
                }
            )
    return extracted_test

def analyze_tests(extracted_test):
    """
    Determine whether values are:

    - low
    - normal
    - high
    """
    results=[]
    for test in extracted_test:
        value=test['value']
        unit=test['unit']
        low,high=test['normal_range']
        if value < low :
            status='low'
        elif value > high:
            status='high'
        else:
            status='normal'
        results.append(
            { **test,
            "status": status
              }
        )
    return results
