FROM python:3.13-slim

# Install basic dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Set workdir
WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .

ARG PYPI_INDEX_URL=https://pypi.org/simple
ENV PYPI_INDEX_URL=${PYPI_INDEX_URL}

# install requirements
RUN pip install --no-cache-dir -r requirements.txt -i $PYPI_INDEX_URL

# Copy the app
COPY . .

# Make entrypoint executable
RUN chmod +x /app/docker-entrypoint.sh

# Set environment
ENV PYTHONUNBUFFERED=1

# Default command
CMD ["python", "-m", "app.main"]