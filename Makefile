docker-compose:= docker compose --env-file .env -f ./docker/compose.yml
docker-compose-dev:= $(docker-compose) -f ./docker/compose.dev.yml # DEV PROFILE ALLOW TO BIND MOUNT THE SOURCE CODE

########INITIALIZE########

setup:
	cp .env.template .env
	sed -e "s/UID=/UID=$$(id -u)/" -e "s/GID=/GID=$$(id -g)/" .env.template > .env

############PROD##########

up:
	$(docker-compose) build --pull --no-cache
	$(docker-compose) up
down:
	$(docker-compose) down
run:
	$(docker-compose) exec -it app python main.py

############DEV###########

dev-up:
	@echo "DEV SCRIPT SHOULD NEVER BEEN USED IN PROD !"
	$(docker-compose-dev) build --pull --no-cache
	$(docker-compose-dev) up

dev-shell:
	$(docker-compose-dev) exec -it app bash
dev-run:
	$(docker-compose-dev) exec -it app python main.py