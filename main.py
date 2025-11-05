# pip install requests
import os, requests
from dotenv import load_dotenv

load_dotenv()  # <--- added this line

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
key = os.environ["AZURE_OPENAI_KEY"]
deployment = "demoGPT-251104"  # <-- change to your deploymentId

r = requests.post(
    f"{endpoint}/openai/deployments/{deployment}/chat/completions?api-version=2024-06-01",
    headers={"api-key": key, "Content-Type": "application/json"},
    json={"messages":[{"role":"user","content":"Say one short sentence about Azure OpenAI."}], "temperature":0.3}
)
print(r.status_code, r.text)
