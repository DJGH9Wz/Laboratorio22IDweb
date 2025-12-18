import requests

r = requests.get("https://httpbin.org/get").json()
print(r["origin"])
print(r["headers"])
print(r["args"])


