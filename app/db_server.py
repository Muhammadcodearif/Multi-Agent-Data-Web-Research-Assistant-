import os
import psycopg
import sqlglot
from sqlglot import exp
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
load_dotenv()
mcp = FastMCP('database')

def validate(sql):
    trees = sqlglot.parse(sql, read='postgres')
    if len(trees) != 1 or not isinstance(trees[0], exp.Query):
        raise ValueError('Only a single SELECT query is allowed')
    if any(n.key in {'insert','update','delete','drop','create','alter','command','into','lock','copy'} for n in trees[0].walk()):
        raise ValueError('Read-only queries required')
    return trees[0].sql(dialect='postgres')

@mcp.tool()
def schema() -> str:
    with psycopg.connect(os.environ['DATABASE_URL']) as c:
        return str(c.execute("SELECT table_name,column_name,data_type FROM information_schema.columns WHERE table_schema='public' ORDER BY table_name,ordinal_position").fetchall())

@mcp.tool()
def query(sql: str) -> str:
    sql = validate(sql)
    with psycopg.connect(os.environ['DATABASE_URL']) as c:
        c.execute('SET TRANSACTION READ ONLY')
        c.execute('SET LOCAL statement_timeout = 5000')
        cur = c.execute(f'SELECT * FROM ({sql}) AS result LIMIT 100')
        return str({'columns':[d.name for d in cur.description], 'rows':cur.fetchall()})

if __name__ == '__main__': mcp.run()
