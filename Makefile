docker-compose:= docker compose --env-file .env -f ./docker/compose.yml
docker-compose-prod:= docker compose --env-file .env -f ./docker/compose.yml -f ./docker/compose.prod.yml

# allow passing arguments from the command line
RUN_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
$(eval $(RUN_ARGS):;@:)

.PHONY: help
help: ## Display this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

########INITIALIZE########

setup: ## Setup environment file
	cp .env.template .env
	sed -e "s/UID=/UID=$$(id -u)/" -e "s/GID=/GID=$$(id -g)/" .env.template > .env

############TOOLS###########

migrate-prod: ## Run database migrations
	$(docker-compose-prod) exec -it app python -m migration.migrate $(RUN_ARGS)
migrate-dev: ## Run database migrations
	$(docker-compose) exec -it app python -m migration.migrate $(RUN_ARGS)
db-dev: ## Run SQL query: make db-dev Q="SELECT * FROM table"
	$(docker-compose) exec -it app python -c "import sqlite3; conn = sqlite3.connect('data/database.sqlite'); cur = conn.cursor(); cur.execute(\"\"\"$(Q)\"\"\"); print(cur.fetchall()); conn.commit()"

############PROD############

up-prod: ## Launch production environment
	@make migrate-prod up
	$(docker-compose-prod) build --pull --no-cache
	$(docker-compose-prod) up
down-prod: ## Stop production environment
	$(docker-compose-prod) down
run-prod: ## Run application in production environment
	$(docker-compose-prod) exec -it app python main.py

############DEV############

up-dev: ## Launch development environment
	@echo "DEV SCRIPT SHOULD NEVER BEEN USED IN PROD !"
	$(docker-compose) build --pull --no-cache
	$(docker-compose) up
down-dev: ## Stop development environment
	$(docker-compose) down
shell-dev: ## Open a shell in the development container
	$(docker-compose) exec -it app bash
run-dev: ## Run application in development environment
	$(docker-compose) exec -it app python main.py