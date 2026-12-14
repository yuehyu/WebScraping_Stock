from sqlalchemy import create_engine, engine

def get_my_lib_conn() -> engine.base.Connection:
  address = "mysql+pymysql://root:YuehAlan0420@localhost:3306/my_lib_data"
  engine = create_engine(address)
  conn = engine.connect()
  return conn