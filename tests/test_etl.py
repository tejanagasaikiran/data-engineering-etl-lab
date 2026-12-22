import sys,unittest;sys.path.insert(0,"src")
from etl import transform
class T(unittest.TestCase):
 def test(self):
  out,rej=transform([{"id":"1","name":"asha","email":"A@B.COM","status":"ACTIVE"},{"id":"1","name":"x","email":"x@y.com","status":"active"}]);self.assertEqual((len(out),rej),(1,1))
