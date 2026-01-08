import requests
import json
from pprint import pprint

fact = requests.get("https://dogapi.dog/api/v2/facts?limit=1")

data = json.loads(fact.content)['data'][0]['attributes']['body']

pprint(data)