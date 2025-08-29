import requests
import json
import pytest


ENDPOINT = 'http://127.0.0.1:8000/nagesh/multiply'

def test_post_request():
    payload = {
    "a": 4,
    "b": 9
}
    response = requests.post(ENDPOINT ,json=payload)
    assert response.status_code==200
    json_response =json.loads(response.text)
    token = json_response[""]
    print(token)