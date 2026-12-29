FROM python:3.13-slim
WORKDIR /app
COPY main.py /app/
RUN pip install --no-cache-dir fastapi uvicorn requests pydantic
ENV PYTHONUNBUFFERED=1
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8090"]
