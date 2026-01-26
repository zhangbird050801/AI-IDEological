#!/bin/sh
set -e

echo "Waiting for MySQL..."
until nc -z -v -w30 mysql 3306; do
  sleep 2
done

echo "Running migrations..."
aerich upgrade || true

echo "Starting services..."
nginx
python run.py