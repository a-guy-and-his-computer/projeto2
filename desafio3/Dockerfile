FROM python:3.9-slim

RUN pip install flask redis psycopg2-binary

COPY app.py .

CMD ["python", "app.py"]