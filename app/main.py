from fastapi import FastAPI, HTTPException

app = FastAPI()

todos = []

@app.post("/todos")
def create_todo(todo: str):
  todos.append(todo)
  return {"message": "Todo Created", "todos": todos}

@app.get("/todos")
def get_todos():
  return {"Todos": todos}

@app.delete("/todos/{i}")
def delete_todo(i:int):
  try:
    removed = todos.pop(i)
    return {"message": f"Todo removed {removed}"}
  except IndexError:
    HTTPException(status_code=404, detail="TODO Not found")
    

