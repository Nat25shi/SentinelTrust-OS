FROM python:3.10-slim
WORKDIR /app
COPY . /app

# Install the project and dependencies
RUN pip install --no-cache-dir .
RUN pip install --no-cache-dir fastapi uvicorn pydantic openai python-dotenv openenv-core>=0.2.0

EXPOSE 7860

# Run the 'server' script defined in pyproject.toml
CMD ["server"]
