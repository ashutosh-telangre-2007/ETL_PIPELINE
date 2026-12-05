FROM python:3.11-slim

WORKDIR /app/

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .


CMD ["sh", "-c", "python ETL_FILE/extract.py && python ETL_FILE/transform.py && python ETL_FILE/load.py"]