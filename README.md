# WeatherGPT

A conversational weather assistant that turns forecasts into advice.

## Features
- GFS forecasts via Open-Meteo, with umbrella, clothing and farming advice
- Automatic heavy rain, heat and wind warnings (not official IMD alerts)
- 10-year temperature and rainfall trend
- English, Hindi and Kannada, with voice input and read-aloud

## Run
    pip install -r requirements.txt
    uvicorn app:app

Open http://localhost:8000

For AI query understanding, set the environment variables `LLM_URL`
(OpenAI-compatible chat completions URL), `LLM_MODEL` and `LLM_KEY`.
Without them, the chat uses keyword rules. Never commit your API key.

## Not yet built
WRF, MQTT/WIS2.0, database, Docker/Kubernetes, GIS maps,
aviation and marine briefings, pushed alerts.
