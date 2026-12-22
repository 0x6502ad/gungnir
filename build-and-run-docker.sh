#!/bin/bash
docker build -t gungnir:latest .

docker run --rm -p 5000:5000 gungnir:latest
