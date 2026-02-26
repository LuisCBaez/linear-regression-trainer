FROM python:3.11

# Use consistent working directory
WORKDIR /code

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["echo", "Build complete. Use docker-compose to run services."]
