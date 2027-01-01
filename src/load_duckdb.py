import duckdb
con =duckdb.connect("/FinOps/data/finops.duckdb")
con.execute("""
    CREATE OR REPLACE TABLE focus AS
    SELECT * FROM read_csv_auto('./FinOps/data/Processed/focus_standardation.csv',
                                sample_size=-1)
""")
print(con.execute("""SELECT COUNT(*) FROM focus""").fetchall())
con.close()