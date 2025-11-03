FROM python:3.12.10-bullseye
WORKDIR /
COPY ./public /public
COPY ./newsite /newsite

ENTRYPOINT ["python3", "-m", "http.server"]
CMD ["8080", "--directory", "public/"]