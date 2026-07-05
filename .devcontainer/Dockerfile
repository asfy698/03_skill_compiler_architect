# Devcontainer environment builder
FROM python:3.11

# Install system dependencies for audio and build
RUN apt-get update && apt-get install -y --no-install-recommends \
    libportaudio2 \
    libsndfile1 \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

