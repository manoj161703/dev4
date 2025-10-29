FROM python:3.11-slim

# set workdir
WORKDIR /app

# copy files
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app_add.py .

# create data dir (empty) so volume can mount
RUN mkdir -p /data

EXPOSE 8501

# Streamlit command: put --server.port 8501 and --server.address 0.0.0.0
CMD ["streamlit", "run", "app_add.py", "--server.port", "8501", "--server.address", "0.0.0.0", "--server.headless", "true"]
