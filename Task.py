from celery import Celery

app = Celery("tasks", broker="redis://localhost:6379/0")

@app.task 
def soma (a,b):
    return a+b

@app.task
def fatorial(n):
    if n < 0:
        raise ValueError("Essa Fatorial não e definido para números negativos")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado