FROM python:3.12

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1


RUN apt update
RUN apt-get upgrade -y
RUN apt-get update -qq 
RUN apt-get install -y build-essential nodejs
RUN apt install npm -y

WORKDIR /usr/src/wapi

COPY requirements.txt ./
RUN pip install --upgrade pip
RUN pip install --no-cache-dir --upgrade -r requirements.txt
COPY . .


WORKDIR /usr/src/wapi/App
