# how to deploy a fastapi app on ec2 
# wihtout db interactions 
from fastapi import FastAPI 

app = FastAPI() 

@app.get("/ping")
def check_ping():
    return {"ping":"pong"}