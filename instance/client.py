import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()

hf_token = os.environ.get("HF_TOKEN")

if not hf_token:
    raise ValueError("HF_TOKEN not provided!")

client = InferenceClient(model="meta-llama/Llama-3.2-3B-Instruct")
