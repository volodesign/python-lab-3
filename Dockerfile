FROM python:3.12-slim

RUN mkdir -p /volodymyr-boiarinov

WORKDIR /app
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app/