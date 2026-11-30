# Genkara Monitor

A Python-based monitoring tool designed to check HTTP endpoint availability, measure response times, and collect performance metrics across multiple services.

The project focuses on building a maintainable monitoring system with concurrent execution, structured logging, historical records, and automated testing.

## Overview

Genkara Monitor periodically checks a configurable list of HTTP endpoints and collects information about their availability and response times.

The monitoring process runs concurrently, allowing multiple endpoints to be checked without waiting for each request to finish sequentially.

Each execution generates a unique ID, which makes it possible to associate results, calculate metrics, and keep track of historical monitoring runs.

## Features

- **HTTP health checks:** validates endpoint availability through HTTP requests.
- **Concurrent execution:** uses `ThreadPoolExecutor` to monitor multiple endpoints simultaneously.
- **Controlled concurrency:** limits the number of in-flight tasks to avoid submitting an unbounded number of requests.
- **Response time measurement:** records request duration in milliseconds.
- **Availability metrics:** calculates the percentage of available endpoints.
- **Latency percentiles:** calculates P50, P90, and P95 using successful endpoint responses.
- **Historical records:** stores monitoring results in CSV files, grouped by execution ID.
- **Structured logging:** logs monitoring activity, warnings, and errors to the console and log files.
- **Log rotation:** automatically rotates log files to prevent unlimited growth.
- **Environment configuration:** manages timeouts, concurrency limits, and performance thresholds through environment variables.
- **Automated testing:** includes unit and integration tests with pytest.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| HTTPX | HTTP requests and timeout handling |
| pytest | Automated testing |
| pytest-cov | Test coverage |
| concurrent.futures | Concurrent endpoint monitoring |
| python-dotenv | Environment variable management |
| CSV | Local historical data storage |
| Logging | Application logging and rotation |

## Architecture

The project is organized by responsibility to keep the monitoring logic separated from persistence, configuration, and application execution.

```text
genkara-monitor/
│
├── src/
│   ├── monitors/
│   │   ├── http_monitor.py
│   │   └── monitor_runner.py
│   │
│   ├── __init__.py
│   ├── config.py
│   ├── history.py
│   ├── logger.py
│   ├── main.py
│   ├── metrics.py
│   ├── monitor_repository.py
│   └── monitor_service.py
│
├── tests/
│   ├── test_config.py
│   ├── test_history.py
│   ├── test_http_monitor.py
│   ├── test_logger.py
│   ├── test_logger_rotation.py
│   ├── test_main.py
│   ├── test_metrics.py
│   ├── test_monitor_repository.py
│   ├── test_monitor_runner.py
│   └── test_monitor_service.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Main components

**HTTP Monitor**

Responsible for checking individual endpoints, handling HTTP errors and timeouts, and measuring response times.

**Monitor Runner**

Coordinates concurrent execution. It maintains a configurable limit of in-flight tasks and preserves the original endpoint order in the returned results.

**Monitor Service**

Orchestrates monitoring executions, generates unique execution IDs, and calculates availability and latency metrics.

**Monitor Repository**

Provides an abstraction for saving and retrieving historical monitoring data.

**Metrics**

Contains the calculations for availability, average response time, and latency percentiles.

**Logger**

Centralizes application logging and configures automatic file rotation.

## Getting Started

### Requirements

- Python 3.12 or later
- Git

### 1. Clone the repository

```bash
git clone https://github.com/NFernandez01/genkara-monitor.git
cd genkara-monitor
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file from the example:

```powershell
Copy-Item .env.example .env
```

Default configuration:

```dotenv
SLOW_RESPONSE_THRESHOLD_MS=2000
REQUEST_TIMEOUT_SECONDS=5.0
ENVIRONMENT=development
MAX_WORKERS=5
```

| Variable | Description | Default |
|---|---|---|
| `SLOW_RESPONSE_THRESHOLD_MS` | Threshold for slow response warnings | `2000` |
| `REQUEST_TIMEOUT_SECONDS` | Maximum request timeout | `5.0` |
| `ENVIRONMENT` | Application environment | `development` |
| `MAX_WORKERS` | Maximum concurrent workers | `5` |

### 5. Run the monitor

From the project root:

```powershell
$env:PYTHONPATH = "src"
python src/main.py
```

The application will execute the configured endpoint checks and display individual results, availability metrics, latency statistics, and historical information.

The initial endpoint examples are defined in `src/main.py`.

## Testing

The project includes automated tests covering the main components and their expected behavior.

Run the complete test suite:

```powershell
python -m pytest -v
```

Run tests with coverage:

```powershell
python -m pytest --cov=src --cov-report=term-missing -v
```

### Current test results

- **42 automated tests passing**
- **99% overall code coverage**
- All core monitoring, metrics, repository, configuration, and logging modules covered.

## Technical Decisions

Some implementation decisions were made to keep the monitoring process predictable and maintainable:

- **Concurrent I/O:** HTTP requests are I/O-bound operations, so threads are used to execute checks concurrently.
- **Bounded task submission:** the runner submits new work as previous tasks complete, instead of putting every endpoint into the executor queue at once.
- **Execution tracking:** each monitoring run receives a UUID to associate its results.
- **Separation of responsibilities:** monitoring, orchestration, persistence, metrics, and presentation are handled by separate modules.
- **Test isolation:** external HTTP requests and persistence operations are mocked where appropriate, keeping automated tests deterministic.
- **Configuration validation:** environment variables are validated before being used by the application.

## Roadmap

The current implementation provides the local monitoring foundation. The next steps are focused on evolving it into a cloud-based monitoring service.

- [ ] Deploy the monitoring process using AWS Lambda.
- [ ] Schedule executions with Amazon EventBridge Scheduler.
- [ ] Integrate monitoring metrics with Amazon CloudWatch.
- [ ] Configure notifications through Amazon SNS.
- [ ] Evaluate persistent historical storage using AWS services.
- [ ] Add internal application metrics and observability.
- [ ] Integrate OpenTelemetry for backend instrumentation.

## Author

**Nahuel Fernández**

Full Stack Developer

- GitHub: [@NFernandez01](https://github.com/NFernandez01)

---

This project is part of my ongoing work to strengthen my experience in Python, software architecture, automated testing, concurrency, and cloud infrastructure.