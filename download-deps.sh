#!/bin/bash
# Download dependencies for offline Docker build

cd "$(dirname "$0")"

echo "Downloading DB2 ODBC CLI driver..."
curl -k -L -o linuxx64_odbc_cli.tar.gz https://public.dhe.ibm.com/ibmdl/export/pub/software/data/db2/drivers/odbc_cli/linuxx64_odbc_cli.tar.gz

echo "Downloading ibm_db Python package..."
pip download --no-cache-dir --dest . ibm_db

echo "Done! Files downloaded:"
ls -lh linuxx64_odbc_cli.tar.gz ibm_db-*.tar.gz
echo ""
echo "Now you can build offline with:"
echo "  docker build --platform linux/amd64 -f Dockerfile.offline -t db2-client ."
