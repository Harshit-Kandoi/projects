# Use the official Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy requirements first (leverage Docker caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose the port App Engine expects
EXPOSE 8080

# Set environment variable for Flask
ENV PORT=8080

# Run the app
CMD ["gunicorn", "-b", ":8080", "app:app"]