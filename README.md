# InfraFlow API
InfraFlow is a production-oriented backend service for managing Linux servers and infrastructure automation jobs through secure REST APIs.
It demonstrates practical backend engineering with **Python, Flask, SQLAlchemy, PostgreSQL, JWT, Paramiko, Docker, Terraform, PyTest, and GitHub Actions**.

---
## Business Problem
Infrastructure teams often repeat the same server checks manually.
Engineers may need to:
- Connect to Linux servers
- Run health checks
- Review disk usage
- Check service status
- Record command output
- Track failures
- Retry failed jobs
- Maintain an audit trail
InfraFlow provides one backend API for these activities.
Authorized users can:
- Register and manage servers
- Create automation jobs
- Track job status
- Review execution logs
- Retry failed jobs
- Store data in PostgreSQL
- Validate AWS infrastructure using Terraform
---
## Main Features
- JWT registration and login
- Server inventory CRUD APIs
- Approved automation jobs
- Optional custom commands
- SSH execution with Paramiko
- Job status and retry tracking
- Execution and audit logs
- PostgreSQL with SQLAlchemy
- Flask-Migrate migrations
- Pagination and filtering
- Centralized error handling
- Docker local environment
- PyTest test suite
- Ruff code checks
- Terraform AWS examples
- GitHub Actions CI
---
## Technology Stack
| Area | Technology |
|---|---|
| Language | Python 3.12 |
| Framework | Flask |
| Authentication | Flask-JWT-Extended |
| ORM | SQLAlchemy |
| Database | PostgreSQL |
| Migrations | Flask-Migrate, Alembic |
| SSH Automation | Paramiko |
| Testing | PyTest, pytest-cov |
| Code Quality | Ruff |
| Containers | Docker, Docker Compose |
| Infrastructure | Terraform |
| Cloud | AWS EC2, S3, Security Groups |
| CI/CD | GitHub Actions |
| Server | Gunicorn |
---
## Architecture
```text
Client / Postman
        |
        v
+-----------------------+
|    Flask REST API     |
|-----------------------|
| JWT Authentication    |
| Request Validation    |
| Error Handling        |
| Audit Logging         |
+-----------+-----------+
            |
      +-----+----------------+
      |                      |
      v                      v
SQLAlchemy ORM          Job Service
      |                      |
      v                      v
 PostgreSQL          Paramiko SSH Client
                             |
                             v
                      Linux Test Server
Terraform
   |
   +---- AWS EC2
   +---- Security Group
   +---- S3 Bucket
```
---
## Project Structure
```text
infraflow-api/
├── app/
│   ├── api/
│   │   ├── auth/
│   │   ├── health/
│   │   ├── jobs/
│   │   └── servers/
│   ├── automation/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── config.py
│   ├── errors.py
│   ├── extensions.py
│   └── __init__.py
├── migrations/
├── scripts/
├── terraform/
├── tests/
├── .github/workflows/
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── requirements.txt
├── run.py
└── README.md
```
---
## Prerequisites
Install:
- Docker Desktop
- Git
- Postman
- Terraform for infrastructure validation
Optional:
- Python 3.12
- VS Code
---
## Local Setup
### 1. Clone the Repository
```bash
git clone https://github.com/your-github-username/infraflow-api.git
cd infraflow-api
```
### 2. Create `.env`
Windows PowerShell:
```powershell
Copy-Item .env.example .env
```
macOS or Linux:
```bash
cp .env.example .env
```
Example configuration:
```env
FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=replace-with-a-secure-secret
JWT_SECRET_KEY=replace-with-a-secure-jwt-secret
DATABASE_URL=postgresql+psycopg2://infraflow:infraflow@db:5432/infraflow
AWS_REGION=us-east-1
AWS_S3_BUCKET=infraflow-reports
SSH_PRIVATE_KEY_PATH=/path/to/private/key
SSH_CONNECT_TIMEOUT=10
SSH_COMMAND_TIMEOUT=30
```
When using Docker, the PostgreSQL hostname must be `db`.
### 3. Start the Application
```bash
docker compose up --build
```
API URL:
```text
http://localhost:5000
```
Health endpoint:
```text
http://localhost:5000/api/v1/health
```
Expected response:
```json
{
  "database": "connected",
  "service": "infraflow-api",
  "status": "healthy"
}
```
---
## Database Setup
Run `db init` only when the `migrations` folder does not exist:
```bash
docker compose exec api flask --app run.py db init
```
Generate the migration:
```bash
docker compose exec api flask --app run.py db migrate -m "Initial database tables"
```
Apply it:
```bash
docker compose exec api flask --app run.py db upgrade
```
Check the active revision:
```bash
docker compose exec api flask --app run.py db current
```
Optional sample data:
```bash
docker compose exec api python scripts/seed.py
```
---
## API Endpoints
### Authentication
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/auth/register` | Register a user |
| POST | `/api/v1/auth/login` | Log in and receive JWT |
### Servers
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/servers` | Add a server |
| GET | `/api/v1/servers` | List servers |
| GET | `/api/v1/servers/{id}` | Get one server |
| PUT | `/api/v1/servers/{id}` | Update a server |
| DELETE | `/api/v1/servers/{id}` | Delete a server |
### Jobs
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/jobs` | Create a job |
| GET | `/api/v1/jobs` | List jobs |
| GET | `/api/v1/jobs/{id}` | Get one job |
| POST | `/api/v1/jobs/{id}/retry` | Retry a failed job |
| GET | `/api/v1/jobs/{id}/logs` | View job logs |
### Health
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/health` | Check API and database |
---
## Example API Flow
### Register
```bash
curl -X POST http://localhost:5000/api/v1/auth/register   -H "Content-Type: application/json"   -d '{"email":"vivek@example.com","full_name":"Vivek Bashaboina","password":"StrongPassword123!"}'
```
### Login
```bash
curl -X POST http://localhost:5000/api/v1/auth/login   -H "Content-Type: application/json"   -d '{"email":"vivek@example.com","password":"StrongPassword123!"}'
```
Copy only the returned `access_token`.
### Add a Server
```bash
curl -X POST http://localhost:5000/api/v1/servers   -H "Authorization: Bearer YOUR_ACCESS_TOKEN"   -H "Content-Type: application/json"   -d '{"name":"development-linux-01","host":"10.0.1.15","port":22,"username":"ec2-user","environment":"development"}'
```
### Create a Job
```bash
curl -X POST http://localhost:5000/api/v1/jobs   -H "Authorization: Bearer YOUR_ACCESS_TOKEN"   -H "Content-Type: application/json"   -d '{"server_id":1,"job_type":"health_check","run_now":false}'
```
---
## Testing
Run all tests:
```bash
docker compose exec api pytest
```
Run with coverage:
```bash
docker compose exec api pytest --cov=app --cov-report=term-missing
```
The test suite covers:
- Registration
- Login
- JWT generation
- Server creation
- Server retrieval
- Server updates
- Job creation
- Database isolation
---
## Code Quality
Run linting:
```bash
docker compose exec api ruff check .
```
Format the code:
```bash
docker compose exec api ruff format .
```
Using Make:
```bash
make lint
make test
make format
```
---
## Terraform Validation
Open the Terraform folder:
```bash
cd terraform
```
Create the variables file:
```powershell
Copy-Item terraform.tfvars.example terraform.tfvars
```
Update the required values:
```hcl
aws_region          = "us-east-1"
environment         = "development"
report_bucket_name  = "your-unique-bucket-name"
ami_id              = "your-valid-ami-id"
instance_type       = "t3.micro"
key_name            = "your-key-pair"
allowed_cidr_blocks = ["YOUR_PUBLIC_IP/32"]
```
Validate:
```bash
terraform init
terraform fmt
terraform validate
```
Expected result:
```text
Success! The configuration is valid.
```
`terraform apply` is optional and may create chargeable AWS resources.
---
## CI/CD
GitHub Actions runs when:
- Code is pushed to `main`
- Code is pushed to `develop`
- A pull request targets `main`
The workflow performs:
1. Repository checkout
2. Python setup
3. Dependency installation
4. Ruff validation
5. PyTest execution
6. Coverage reporting
Workflow:
```text
.github/workflows/ci.yml
```
---
## Security Notes
- Passwords are stored as hashes.
- Protected endpoints require JWT.
- Secrets are loaded from environment variables.
- `.env` is excluded from Git.
- Terraform state is excluded from Git.
- SSH keys are not stored in the database.
- Paramiko rejects unknown host keys.
- SQLAlchemy handles database operations.
- AWS access should be restricted by CIDR.
- Custom commands need a stricter allowlist before production use.
---
## Current Limitations
The following items are planned but not fully implemented:
- AWS S3 report upload
- CloudWatch log publishing
- Background job processing
- Full role-based permissions
- Swagger or OpenAPI UI
- AWS RDS deployment
- Production secrets management
---
## Quick Verification
The project is working when:
- Docker starts successfully
- Health endpoint returns `healthy`
- Registration returns `201`
- Login returns a JWT
- Server creation succeeds
- Server listing succeeds
- Job creation succeeds
- Job listing succeeds
- PyTest passes
- Ruff passes
- PostgreSQL tables exist
- Terraform validation succeeds
---
## Stop the Project
Stop containers:
```bash
docker compose down
```
Remove containers and local database data:
```bash
docker compose down -v
```
Use `-v` only when you intentionally want to delete the PostgreSQL volume.
---
## Author
**Vivek Bashaboina**  
Software Developer
Backend focus: Python, Flask, REST APIs, SQLAlchemy, PostgreSQL, AWS, Terraform, automation, testing, and CI/CD.