import streamlit as st
import pandas as pd
import numpy as np
import duckdb

st.title("Hello world: This is my first streamlit app: Mister :green[Chaiwat Nontamart] Id :blue[683020568-8]")

DB_PATH = "northwind_dw.duckdb"

def query(sql):
    con = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        return con.execute(sql).df()
    finally:
        con.close()

st.title("ชื่อตารางใน คลังข้อมูล Northwind")

tables = query("""
    select  table_schema as schema,
            table_name as "table",
            table_type as type
    from information_schema.tables
    where table_schema not in ('information_schema', 'pg_catalog')
    order by 1, 2
""")

st.table(tables.set_index("schema"))