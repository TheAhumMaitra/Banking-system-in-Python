# Use Python 3.14 base image
FROM python:3.14-slim

# Set working directory inside container
WORKDIR /app

# Copy your project files to the container
COPY . /app

# Default command to run your app (change 'oop_project.py' if needed)
CMD ["python", "oop_project.py"]
