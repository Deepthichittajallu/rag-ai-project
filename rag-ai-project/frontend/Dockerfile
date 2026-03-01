FROM python:3.11

WORKDIR /app

RUN pip install --upgrade pip

COPY requirements.txt .
RUN pip install streamlit requests

COPY app.py .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]