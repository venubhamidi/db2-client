# DB2 Docker Client

A simple Docker container that connects to a remote DB2 database, executes a query, and prints the results.

## Features

- Lightweight Python 3.11-based container
- IBM DB2 client libraries pre-installed
- Credentials hardcoded in Dockerfile (edit once, run anywhere)
- Query passed as argument (no need to edit code)
- Stays running for debugging
- Clear output with connection details and query results

## Prerequisites

- Docker installed on your system
- Access to a remote DB2 database
- DB2 connection credentials (host, port, database, username, password)

## Setup

### Step 1: Edit Credentials in Dockerfile

Open `Dockerfile` and replace the placeholder values with your DB2 credentials (lines 25-29):

```dockerfile
# DB2 Connection Credentials - EDIT THESE VALUES
ENV DB2_HOST=your-db2-host.example.com
ENV DB2_PORT=50000
ENV DB2_DATABASE=SAMPLE
ENV DB2_USER=your-username
ENV DB2_PASSWORD=your-password
```

### Step 2: Build the Docker Image

```bash
docker build -t db2-client .
```

## Usage

### Run with Default Test Query

This runs a simple test query that works on any DB2 database:

```bash
docker run db2-client
```

### Run with Custom Query

Pass your SQL query as an argument:

```bash
docker run db2-client "SELECT * FROM YOUR_TABLE LIMIT 10"
```

## View Output

The container will output results directly to the console. If you run in detached mode with `-d`, view logs:

```bash
docker logs <container-id>
```

Or name your container:

```bash
docker run --name db2-test db2-client
docker logs db2-test
```

Expected output:
```
============================================================
DB2 Connection Test
============================================================

Connection Details:
  Host:     your-db2-host.example.com
  Port:     50000
  Database: SAMPLE
  User:     your-username

Connecting to DB2...
✓ Successfully connected to DB2!

Executing query:
  SELECT 1 AS TEST_VALUE FROM SYSIBM.SYSDUMMY1

Query Results:
------------------------------------------------------------
Row 1: (1,)
------------------------------------------------------------
Total rows returned: 1

✓ Connection closed successfully

============================================================
Test completed successfully!
============================================================
```

## Example Queries

Here are some example queries you can run:

```bash
# Test connection
docker run db2-client

# Select from a table
docker run db2-client "SELECT * FROM EMPLOYEES WHERE DEPT = 'IT'"

# Count rows
docker run db2-client "SELECT COUNT(*) FROM ORDERS"

# Join tables
docker run db2-client "SELECT e.NAME, d.DEPT_NAME FROM EMPLOYEES e JOIN DEPARTMENTS d ON e.DEPT_ID = d.ID"
```

## Troubleshooting

### Connection Errors

If you see connection errors:
1. Verify your DB2 host is accessible from your Docker container
2. Check that the port is correct (default is 50000)
3. Confirm your credentials are correct
4. Ensure the database name matches your DB2 instance

### Check Container Status

```bash
docker ps -a | grep db2-test
```

### Stop and Remove Container

```bash
docker stop db2-test
docker rm db2-test
```

## Security Notes

- Credentials are stored in the Dockerfile - do not commit to version control if it contains real passwords
- For production, use Docker secrets or environment variables
- This setup is designed for simplicity - consider proper secrets management for production use

## Files

- `Dockerfile` - Container definition with DB2 client setup and credentials (edit lines 25-29)
- `db2_query.py` - Python script that connects and queries DB2
- `README.md` - This file

## License

Free to use and modify as needed.
