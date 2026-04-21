FROM python:3.11-slim

#Setting working directory
WORKDIR /app

#Copying requirements first
COPY requirements.txt .

#Installing dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copying project files
COPY . .

# Exposing port 8080
EXPOSE 8080

# Run the application
CMD ["python", "app.py"]
