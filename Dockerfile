FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY travelplanner.py config.py initialise_db.py populate_db.py schema.sql ./

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "travelplanner:app"]