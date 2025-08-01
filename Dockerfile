FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --break-system-packages -r requirements.txt

COPY app.py .
COPY config.py .

VOLUME /app/pdf_volume

EXPOSE 5001

CMD ["python", "app.py"]