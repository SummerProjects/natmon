#!/usr/bin/env bash

set -e

echo "Starting GX services..."

docker compose config >/dev/null
docker compose up -d --force-recreate

echo "Waiting for services..."
sleep 4

docker compose exec -T proxy nginx -t

echo
docker compose ps

echo
echo "GX services are ready:"
echo "Dashboard:   http://gxproject.test"
echo "Website:     http://site.gxproject.test"
echo "File server: http://files.gxproject.test"
echo "Git repo:    http://git.gxproject.test"