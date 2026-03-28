FROM python:3.12-slim

WORKDIR /app

COPY step169.py /app/step169.py

RUN pip install fastapi uvicorn

EXPOSE 8000

CMD ["uvicorn", "step169:app", "--host", "0.0.0.0", "--port", "8000"]