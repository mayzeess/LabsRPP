FROM python:3.10

WORKDIR /app
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt
COPY . /app/
WORKDIR /app/Lab9RPP

CMD ["gunicorn", "Lab7RPP.wsgi:application", "--bind", "0.0.0.0:8000"]