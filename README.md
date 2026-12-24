# CI-CD

A minimal Python web application packaged as a Docker image.

## Run locally

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open `http://localhost:8000/`. The health endpoint is available at
`http://localhost:8000/health`.

## Build and run with Docker

```powershell
docker build -t python-web-app .
docker run --rm -p 8000:8000 python-web-app
```