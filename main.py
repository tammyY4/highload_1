import datetime
from fastapi import FastAPI, Form, Response, Request
from fastapi.responses import JSONResponse
from typing import Any, Dict, List

app = FastAPI(title="Highload HW1")

date = {}
name = {}

@app.get("/date", response_model=List[Dict[str, int]])

def current_date():
  time = datetime.date.today()
  if ((not date) or date.get('day') != time.day):
    date.update({"day": time.day, "month": time.month, "year": time.year})
  curr_d = [date] * 10000
  return JSONResponse(content=curr_d)

@app.get("/name", response_model=List[Dict[str, str]])
def current_name(name: str = Form(...)):
  if ((not name) or name.get('name') != name):
    name.update({"name": name})
  curr_n = [name] * 10000
  return JSONResponse(content=curr_n)


@app.get("/")
def check_out():
  return {'status': 'done'}
