"""Quick test: run `python test_client.py` while the server is running."""
import httpx
import json

topic = "Tech job market in 2025"

print(f"Running market intelligence for: '{topic}'\n")

with httpx.stream("POST", "http://localhost:8000/research", json={"topic": topic}, timeout=120) as r:
    for line in r.iter_lines():
        if line.startswith("data: "):
            event = json.loads(line[6:])
            if event["type"] == "log":
                print(f"[LOG] {event['message']}")
            elif event["type"] == "report":
                print("\n=== FINAL REPORT ===")
                print(event["content"])
            elif event["type"] == "done":
                print("\n[DONE]")
