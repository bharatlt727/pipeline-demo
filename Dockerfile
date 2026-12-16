FROM python:3.12-slim
WORKDIR /app
COPY calc.py app.py ./
CMD ["python", "app.py"]
