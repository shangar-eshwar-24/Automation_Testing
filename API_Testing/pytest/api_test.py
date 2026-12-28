import requests
import pytest

url = ["https://jsonplaceholder.typicode.com/posts/",
       "https://jsonplaceholder.typicode.com/posts/1/",
       "https://jsonplaceholder.typicode.com/posts/2/",
       "https://jsonplaceholder.typicode.com/users/"
]

class api:
    def __init__(self, url):
        self.url = url

    def get(self):
        response = requests.get(self.url, "1")
        print(response.status_code)
        # print(response.json())

    def post(self, data):
        resp = requests.post(self.url, json=data)
        print(resp.status_code)
        print(resp.json())
         
    def put(self, data1):
        resp = requests.put(self.url+"2", json=data1)
        print(resp.status_code)
        print(resp.json())

    def delete(self):
        delt = requests.delete(self.url+"1")
        print(delt.status_code)
        print(delt.json())

@pytest.mark.parametrize("link", url)
def test_api(link):
    data = {
            "user-id" : 2,
            "id" : 100,
            "title" : "Encyclopedia",
            "body" : "Explore the World..."
    }
    data1 = {
        "user-id" : 2,
        "id" : 1,
        "title" : "Encyclopedia",
        "body" : "Explore the Battle World..."        
    }
    
    obj1 = api(link)
    obj1.get()
    obj1.post(data)
    obj1.put(data1)
    obj1.delete()
