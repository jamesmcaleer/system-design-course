# Start from an image that has Linux and Python
FROM python:3.13-slim

# Work in this folder inside the image
WORKDIR /app

# Install the libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy in our code
COPY main.py .

# What to run when a container starts
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
