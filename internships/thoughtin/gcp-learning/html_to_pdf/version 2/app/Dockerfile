FROM python:3.10-slim

# Install system dependencies for wkhtmltopdf
RUN apt-get update && apt-get install -y --no-install-recommends \
    wkhtmltopdf \
    build-essential \
    libssl-dev \
    libxrender1 \
    libxext6 \
    libjpeg62-turbo \
    xfonts-75dpi \
    xfonts-base \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY . .

# Expose the port your app runs on
EXPOSE 5000

# Run the Flask application
CMD ["python", "app.py"]
