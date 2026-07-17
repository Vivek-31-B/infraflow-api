install:
	pip install -r requirements.txt

run:
	flask --app run.py run --debug

test:
	pytest --cov=app --cov-report=term-missing

lint:
	ruff check .

format:
	ruff format .

docker-up:
	docker compose up --build

docker-down:
	docker compose down
