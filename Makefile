ifneq (,$(wildcard ./.env))
	include .env
	export
endif

db-export:
	PGPASSWORD=$(DATABASE_PASSWORD) pg_dump -c -h $(DATABASE_HOST) -p $(DATABASE_PORT) -U $(DATABASE_USER) -d $(DATABASE_NAME) -f $(DATABASE_NAME)_dump.sql

db-import:
	PGPASSWORD=$(DATABASE_PASSWORD) psql -h $(DATABASE_HOST) -p $(DATABASE_PORT) -U $(DATABASE_USER) -d $(DATABASE_NAME) < $(DATABASE_NAME)_dump.sql

uv-freeze:
	uv export --no-dev --no-hashes --no-annotate | awk '{print $$1}' FS=' ;' > requirements.txt
	echo "-r requirements.txt" > requirements.dev.txt
	uv export --only-dev --no-hashes --no-annotate | awk '{print $$1}' FS=' ;' >> requirements.dev.txt
