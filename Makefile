.PHONY: dev-backend dev-frontend test sim up down
dev-backend:
	cd backend && uvicorn app.main:app --reload --port 8000
dev-frontend:
	cd frontend && npm run dev
test:
	cd backend && python -m pytest -q
sim:
	python simulator/sim_nodes.py --scenario flood_event --interval 1
up:
	docker compose -f infra/docker-compose.yml --env-file .env up --build
down:
	docker compose -f infra/docker-compose.yml down
