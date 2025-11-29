FROM python:3.9-slim

ENV PYTHONUNBUFFERED=1

RUN pip install requests

COPY client.py .

CMD ["python", "client.py"]