# Use the official Python image
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Copy the requirements file
COPY requirements.txt .

# Install dependencies (assume flask is in requirements.txt)
RUN pip install --no-cache-dir -r requirements.txt

# Copy app file
COPY . .

# The app runs on port 5000
EXPOSE 5000

# Start the application
CMD ["python", "app.py"]