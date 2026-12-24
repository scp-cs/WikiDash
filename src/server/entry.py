# Builtins
import sys

# External
import uvicorn
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

# Internal
from server.constants import APP_VERSION
from wikidash.cli import main

app = FastAPI()

@app.get('/',
         response_class=PlainTextResponse)
def index():
    return f"WikiDash Server Edition v{APP_VERSION} running"

@app.get('/status')
def server_status():
    return {'version': APP_VERSION}

@app.get('/run')
def run_backup():
    main()

def app_main():
    uvicorn.run(app, port=5555, log_level='info')

if __name__ == '__main__':
    sys.exit(app_main())