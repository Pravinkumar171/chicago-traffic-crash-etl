import psycopg2
from dotenv import load_dotenv
from sqlalchemy import create_engine
from models import Model, CrashRecord

load_dotenv('connection.env')

url = os.environ.get('url')

engine = create_engine(url)

try:
    connection = engine.connect()
    print("Connection Successful!")
    connection.close()
except Exception as e:
    print(f"Connection Failed: {e}")

df = pd.read_csv('cleaned_dataset.csv')
df['crash_date'] = pd.to_datetime(df['crash_date'])
df['report_date'] = pd.to_datetime(df['report_date'])

Model.metadata.create_all(engine)

engine.dispose()

