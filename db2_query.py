#!/usr/bin/env python3
"""
Simple DB2 database query script.
Connects to a remote DB2 database and executes a test query.
"""

import os
import sys
import ibm_db

def get_connection_string():
    """Build DB2 connection string from environment variables."""
    db2_host = os.getenv('DB2_HOST', 'localhost')
    db2_port = os.getenv('DB2_PORT', '50000')
    db2_database = os.getenv('DB2_DATABASE', 'SAMPLE')
    db2_user = os.getenv('DB2_USER', 'db2inst1')
    db2_password = os.getenv('DB2_PASSWORD', '')

    conn_str = (
        f"DATABASE={db2_database};"
        f"HOSTNAME={db2_host};"
        f"PORT={db2_port};"
        f"PROTOCOL=TCPIP;"
        f"UID={db2_user};"
        f"PWD={db2_password};"
    )

    return conn_str

def main():
    """Main function to connect to DB2 and execute query."""
    print("=" * 60)
    print("DB2 Connection Test")
    print("=" * 60)

    # Get query from command line argument or use default
    if len(sys.argv) > 1:
        query = sys.argv[1]
    else:
        # Default test query that works on any DB2 database
        query = "select * from f0654dba.trppkg where pkg_id=4652371"

    # Get connection parameters
    db2_host = os.getenv('DB2_HOST', 'localhost')
    db2_port = os.getenv('DB2_PORT', '50000')
    db2_database = os.getenv('DB2_DATABASE', 'SAMPLE')
    db2_user = os.getenv('DB2_USER', 'db2inst1')

    print(f"\nConnection Details:")
    print(f"  Host:     {db2_host}")
    print(f"  Port:     {db2_port}")
    print(f"  Database: {db2_database}")
    print(f"  User:     {db2_user}")
    print()

    # Build connection string
    conn_str = get_connection_string()

    try:
        # Connect to DB2
        print("Connecting to DB2...")
        conn = ibm_db.connect(conn_str, "", "")
        print("✓ Successfully connected to DB2!")
        print()

        print(f"Executing query:")
        print(f"  {query}")
        print()

        stmt = ibm_db.exec_immediate(conn, query)

        # Fetch and print results
        print("Query Results:")
        print("-" * 60)

        row_count = 0
        result = ibm_db.fetch_tuple(stmt)

        while result:
            row_count += 1
            print(f"Row {row_count}: {result}")
            result = ibm_db.fetch_tuple(stmt)

        print("-" * 60)
        print(f"Total rows returned: {row_count}")
        print()

        # Close connection
        ibm_db.close(conn)
        print("✓ Connection closed successfully")
        print()
        print("=" * 60)
        print("Test completed successfully!")
        print("=" * 60)

    except Exception as e:
        print(f"✗ Error: {str(e)}", file=sys.stderr)
        print()
        print("=" * 60)
        print("Test failed!")
        print("=" * 60)
        sys.exit(1)

if __name__ == "__main__":
    main()
