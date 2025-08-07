import requests
headers = {
  "Authorization": "Bearer sk-wqhhsltkxgtkutuelgtocfzarqaaectyywghxnpittjbmvfe",
  "Content-Type": "application/json"
}
payload = {
  "model": "deepseek-ai/DeepSeek-V2.5",
  "messages": [{"role":"user","content":"你好"}]
}
response = requests.post("https://api.siliconflow.cn/v1/chat/completions", json=payload, headers=headers)

print(response.json()['choices'][0]['message']['content'])