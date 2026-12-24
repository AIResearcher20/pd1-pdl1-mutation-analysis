import requests
import json
import time

API = "https://biosig.lab.uq.edu.au/mmcsm_ppi/api/manual"
JOB_ID = "179808475192"

for attempt in range(30):

response = requests.get(  
    API,  
    data={"job_id": JOB_ID},  
    timeout=120  
)  

print("Attempt:", attempt + 1)  
print("HTTP:", response.status_code)  

response.raise_for_status()  
result = response.json()  

if result.get("message", "").upper() == "RUNNING":  
    print("Job is still processing...")  
    time.sleep(20)  
    continue  

with open(  
    "/content/mmcsm_ppi_results.json",  
    "w"  
) as f:  
    json.dump(result, f, indent=4)  

print("\nRESULT RECEIVED!")  
print(json.dumps(result, indent=4))  
break

else:
print("Job is still processing. Run the retrieval cell again later.")

خروجی

HTTP: 200

RESULT RECEIVED!
{
"status": "RUNNING",
"job_id": 179808475192
}
