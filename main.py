import uvicorn
from config import app
from routes import upload_csv_route

if __name__ == '__main__':
    uvicorn.run(app, host='localhost', port=8000)
