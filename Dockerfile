FROM python:3.12.9-alpine
LABEL maintainer="Edvaldo Melo <emeloppgi@gmail.com>"

WORKDIR /app

COPY requirements.txt .

RUN apk update && apk add --no-cache build-base
RUN pip install uv
RUN uv pip install --system --no-cache -r requirements.txt

COPY . /app

ENV PYTHONPATH=/app

EXPOSE 8000

CMD ["python", "-m", "src.main"]