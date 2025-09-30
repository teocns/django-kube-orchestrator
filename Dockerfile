FROM python:3.9
ENV PYTHONBUFFERED=1
WORKDIR /usr/src/app
ADD ./requirements.txt . 
RUN pip3 install -r requirements.txt
COPY /. .
