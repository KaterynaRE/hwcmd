import subprocess
import os

model_path = r"C:\Users\Home\Desktop\ITStep\pythonWeb\myproject\diffusin_project\models\stable-diffusion-v1-5-pruned-emaonly-Q4_0.gguf"
prompt_path = r"prompt.txt"
output = "result.png"
sd_path = r"stable-diffusion.cpp\build\bin\Release\sd.exe"

if not os.path.exists(sd_path):
    raise FileNotFoundError(f"sd.exe не знайдено: {sd_path}")
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Модель не знайдено: {model_path}")
if not os.path.exists(prompt_path):
    raise FileNotFoundError(f"Файл промпта не знайдено: {prompt_path}")

with open(prompt_path, "r", encoding="utf-8") as f:
    prompt_text = f.read().strip()

cmd = [
     sd_path,
    "--model", model_path,
    "--prompt", prompt_text,
    "--output", output,
    "--width", "256",
    "--height", "256",
    "--steps", "30",
    "--seed", "42",
]

subprocess.run(cmd)