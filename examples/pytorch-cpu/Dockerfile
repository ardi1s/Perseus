FROM python:3.12-slim
RUN --mount=type=secret,id=ca,target=/etc/ssl/certs/ca-certificates.crt \
    pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch==2.8.0 numpy==2.2.6
COPY --chmod=0444 train.py /train.py
USER 10001
CMD ["python", "-u", "/train.py"]
