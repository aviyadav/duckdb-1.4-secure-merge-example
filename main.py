import duckdb

def secure_demo():
    # Create an encrypted database
    con = duckdb.connect("secure.duckdb", config={"password": "password"})


    # Create a sample table and insert data
    con.execute("CREATE TABLE users (id INTEGER, name TEXT)")
    con.execute("INSERT INTO users VALUES (1, 'Alice'), (2, 'Bob')")

    # Query the data
    result = con.execute("SELECT * FROM users").fetchall()

    print(result)  # Output: [(1, 'Alice'), (2, 'Bob')]

    # Close the connection
    con.close()

def merge_example():
    con = duckdb.connect()

    # Create a target table
    con.execute("CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT, status TEXT)")
    con.execute("INSERT INTO customers VALUES (1, 'Alice', 'active'), (2, 'Bob', 'inactive')")

    # Create a source table
    con.execute("CREATE TABLE updates(id INTEGER, name TEXT, status TEXT)")
    con.execute("INSERT INTO updates VALUES (2, 'Bob', 'active'), (3, 'Charlie', 'active')")

    # Perform a MERGE
    con.execute("""
    MERGE INTO customers AS c
    USING updates AS u
    ON c.id = u.id
    WHEN MATCHED THEN
        UPDATE SET name = u.name, status = u.status
    WHEN NOT MATCHED THEN
        INSERT (id, name, status) VALUES (u.id, u.name, u.status)
    """)

    # See the results
    print(con.execute("SELECT * FROM customers").fetchall())

def parquet_example():
    
    remorte_df = duckdb.query("""
        SELECT * FROM 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2020-01.parquet' LIMIT 10
    """)
    print(remorte_df.df())

    # local_file = "data/flights-1m.parquet"
    local_file = "data/house-price.parquet"

    local_df = duckdb.query(f"""
        SELECT * FROM '{local_file}'        
    """).df()

    print(local_df)

if __name__ == "__main__":
    # secure_demo()
    # merge_example()
    parquet_example()