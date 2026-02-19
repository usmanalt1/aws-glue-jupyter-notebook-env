#!/bin/bash
echo "Starting services..."
docker-compose up -d
sleep 3
echo "Starting Jupyter Lab..."
docker-compose exec aws-glue-python bash -l -c "jupyter lab --ip=0.0.0.0 --port=8888 --no-browser --allow-root --NotebookApp.token='' --NotebookApp.password=''"
