FROM python:3.12-slim
WORKDIR /app
COPY analisador.py .
COPY exemplo_auth.log auth.log
CMD ["python", "analisador.py"]