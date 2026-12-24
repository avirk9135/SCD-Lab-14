FROM python:3.14-slim-trixie
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
COPY notifications/ notifications/
RUN useradd --create-home --uid 10001 app
USER app
CMD ["python", "main.py"]
