FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
RUN pip install bandit
EXPOSE 5000
CMD ["python", "app.py"]
