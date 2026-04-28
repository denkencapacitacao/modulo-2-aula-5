FROM python:3.11-alpine
WORKDIR /app
RUN addgroup -g 1000 appgroup && adduser -D -u 1000 -G appgroup appuser
COPY app.py .
RUN mkdir -p /data/staging /data/processed && chown -R appuser:appgroup /data
USER appuser
CMD ["python", "app.py"]
