import pytest
from app.db_server import validate

def test_select(): assert validate('SELECT * FROM sales')
@pytest.mark.parametrize('sql',['DELETE FROM sales','SELECT 1; DROP TABLE sales','SELECT * INTO new_table FROM sales'])
def test_reject(sql):
    with pytest.raises(ValueError): validate(sql)
