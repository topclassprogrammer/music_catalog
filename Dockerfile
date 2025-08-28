FROM python:3.13-slim-bookworm
COPY /requirements.txt /
RUN pip install -r /requirements.txt
COPY /catalog /app/catalog
COPY /scripts /scripts
WORKDIR /app/catalog
