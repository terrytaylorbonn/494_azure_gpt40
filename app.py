# pip install gradio python-dotenv requests
import os, json, requests
from dotenv import load_dotenv
import gradio as gr

load_dotenv()

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
key = os.environ["AZURE_OPENAI_KEY"]
deployment = os.environ.get("AZURE_OPENAI_DEPLOYMENT", "demoGPT-251104")  # optional override via .env

API_VERSION = "2024-06-01"

def chat(user_text):
    try:
        r = requests.post(
            f"{endpoint}/openai/deployments/{deployment}/chat/completions?api-version={API_VERSION}",
            headers={"api-key": key, "Content-Type": "application/json"},
            json={"messages":[{"role":"user","content": user_text}], "temperature":0.3}
        )
        # Show HTTP errors cleanly
        if r.status_code != 200:
            return f"HTTP {r.status_code}\n{r.text}"

        data = r.json()
        # Azure returns choices[0].message.content
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Error: {e}"

demo = gr.Interface(
    fn=chat,
    inputs=gr.Textbox(label="Ask Azure OpenAI", placeholder="Type your prompt…", lines=4),
    outputs=gr.Textbox(label="Response", lines=8),
    title="Azure OpenAI • Minimal UI",
    description="Reads AZURE_OPENAI_ENDPOINT / KEY / (optional) AZURE_OPENAI_DEPLOYMENT from .env"
)

if __name__ == "__main__":
    demo.launch()
