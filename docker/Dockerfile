FROM python:3 AS base

ARG UID=1000
ARG GUID=1000

WORKDIR /usr/src/app

# Create a non-root user to run the application
RUN groupadd -g ${GUID} app-user
RUN useradd -m -s /bin/bash -u ${UID} -g ${GUID} app-user

# Allow app-user to use data directory
RUN mkdir -p /usr/src/app/data && \
    chown -R app-user:app-user /usr/src/app/data

USER app-user

COPY app/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=app-user:app-user docker/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

FROM base AS prod

COPY --chown=app-user:app-user ./app .

CMD [ "python", "main.py" ]