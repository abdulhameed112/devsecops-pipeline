import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","app"))
from main import app
def test_health():
 c=app.test_client(); assert c.get("/healthz").status_code==200
 assert c.get("/").get_json()["service"]=="demo-api"
