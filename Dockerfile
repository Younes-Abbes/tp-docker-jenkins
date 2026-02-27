# 1. Use a lightweight base image
FROM python:3.9-alpine

# 2. Create a non-root user for security purposes
RUN adduser -D myuser

# 3. Set the working directory
WORKDIR /app

# 4. Cache optimization: Copy requirements first
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the application code
COPY . .

# 6. Change ownership of the files to our secure user
RUN chown -R myuser:myuser /app

# 7. Switch to the non-root user
USER myuser

# 8. Expose the port (informative)
EXPOSE 80

# 9. Default command to run the application
CMD ["python", "app.py"]
