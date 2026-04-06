from fastapi import FastAPI
import uvicorn


mafia_app = FastAPI(title='Duolingo')


if __name__ == '__main__':
    uvicorn.run(mafia_app, host='127.0.0.1', port=8000)
