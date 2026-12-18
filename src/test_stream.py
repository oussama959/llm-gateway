import json
import codecs
import urllib.request

data = json.dumps({"question": "Explain what an API is in 5 sentences."}).encode()
req = urllib.request.Request("http://127.0.0.1:8000/chat/stream", data=data,
                             headers={"Content-Type": "application/json"})
decoder = codecs.getincrementaldecoder("utf-8")()

with urllib.request.urlopen(req) as response:
    while chunk := response.read1(64):
        print(decoder.decode(chunk), end="", flush=True)
print()