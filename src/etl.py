import csv
def transform(rows):
 seen=set(); out=[]; rejected=0
 for r in rows:
  key=r["id"].strip()
  if not key or key in seen or not r["email"].strip(): rejected+=1; continue
  seen.add(key); out.append({"id":key,"name":r["name"].title(),"email":r["email"].lower(),"status":r["status"].lower()})
 return out,rejected
if __name__=="__main__": print(transform([{"id":"1","name":"asha","email":"A@B.COM","status":"ACTIVE"}]))
