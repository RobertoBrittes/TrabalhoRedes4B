FROM python:3.8-slim
WORKDIR /app
RUN pip install --no-cache-dir streamlit
COPY main.py .
CMD ["streamlit", "run", "main.py"]