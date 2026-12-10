FROM python:3.14-slim
RUN apt-get update && apt-get install -y --no-install-recommends default-jre-headless curl \
    && curl -fsSL https://github.com/allure-framework/allure2/releases/download/2.46.2/allure-2.46.2.tgz \
    | tar -xz -C /opt \
    && ln -s /opt/allure-2.46.2/bin/allure /usr/local/bin/allure \
    && apt-get purge -y curl && apt-get autoremove -y && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["sh", "-c", "pytest; code=$?; allure generate allure-results --single-file -o allure-report --clean && exit $code"]
