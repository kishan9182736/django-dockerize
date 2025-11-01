# Use official Python 3.10 image
FROM python:3.10

# Set working directory inside container
WORKDIR /app

# Copy all project files into container
COPY . /app

# Install Django
RUN pip install --no-cache-dir django

# Expose port 8000
EXPOSE 8000

# Start Django server
CMD ["python", "devops/manage.py", "runserver", "0.0.0.0:8000"]

