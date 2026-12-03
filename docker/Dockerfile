FROM python:3.11-slim

WORKDIR /app
RUN mkdir -p /app/logs

COPY app/ /app/app/
COPY database/ /app/database/

CMD ["python3", "app/main.py"]
