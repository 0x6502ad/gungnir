#!/bin/bash
docker build -t my-flask-app:latest .

docker run --rm -p 5000:5000 my-flask-app:latest
