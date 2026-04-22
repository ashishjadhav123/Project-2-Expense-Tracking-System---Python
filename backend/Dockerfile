FROM python:3.12-slim

WORKDIR /server

# We will copy this from the root context
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy the backend folder contents
COPY . .

EXPOSE 8000

CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000"]