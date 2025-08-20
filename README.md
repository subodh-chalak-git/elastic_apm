# Django with Elastic APM Integration

This project provides a complete, dockerized setup to demonstrate the integration of a Django application with the Elastic Stack for Application Performance Monitoring (APM).

It uses Docker Compose to spin up Elasticsearch, Kibana, and the APM Server, providing a ready-to-use environment for monitoring your Django application's performance, tracking errors, and analyzing transactions.

## Features

-   **Dockerized Environment**: Easily set up the entire Elastic Stack with a single command.
-   **Pre-configured Services**: Elasticsearch, Kibana, and APM Server are configured to work together out-of-the-box for local development.
-   **Django Integration Guide**: Clear instructions on how to configure your Django project to send data to the APM Server.

## Prerequisites

Before you begin, ensure you have the following installed on your system:

-   [Docker](https://www.docker.com/get-started)
-   [Docker Compose](https://docs.docker.com/compose/install/)

## Getting Started

Follow these steps to get the monitoring stack and your Django application up and running.

### 1. Clone the Repository

If you haven't already, clone this project to your local machine.

```bash
git clone <your-repository-url>
cd <your-project-directory>
```

### 2. Start the Elastic Stack

Run the following command from the root of the project directory (where `docker-compose.yml` is located) to start all the necessary services.

```bash
docker-compose up -d
```

This command will download the required Docker images and start the containers in the background.

To check if the services are running, you can use:
```bash
docker-compose ps
```

You should see `elasticsearch`, `kibana`, and `apm-server` with a state of `Up`.

### 3. Configure Your Django Application

To enable APM in your Django project, you need to install the Elastic APM Python agent and configure it in your `settings.py`.

**a. Install the APM agent:**

```bash
pip install elastic-apm
```

**b. Update `settings.py`:**

Add `elasticapm.contrib.django` to your `INSTALLED_APPS` and configure the `ELASTIC_APM` settings.

```python
# settings.py

INSTALLED_APPS = [
    'elasticapm.contrib.django',
    # ... other apps
]

ELASTIC_APM = {
    'SERVICE_NAME': 'my-django-app', # Replace with your service name
    'SECRET_TOKEN': '', # Not needed if APM Server is not configured with a secret token
    'SERVER_URL': 'http://localhost:8200', # APM Server URL
    'ENVIRONMENT': 'development', # Optional: e.g., 'production', 'development'
    'DEBUG': True, # Sends performance metrics in DEBUG mode
}

MIDDLEWARE = [
    'elasticapm.contrib.django.middleware.TracingMiddleware',
    # ... other middleware
]
```
> **Note:** Ensure `elasticapm.contrib.django.middleware.TracingMiddleware` is one of the first entries in your `MIDDLEWARE` list to capture as much data as possible.

### 4. Run Your Django Application

Start your Django development server as you normally would:

```bash
python manage.py runserver
```

Now, interact with your application by visiting a few pages to generate some transaction data.

## Usage

Once the stack is running and your application is sending data, you can explore the APM data in Kibana.

-   **Kibana**: Open your web browser and navigate to http://localhost:5601.
-   **APM Dashboard**: In the Kibana sidebar, go to **Observability > APM**. You should see your service (`my-django-app` or whatever you named it) listed. Click on it to view detailed performance metrics, transactions, and errors.

### Service Endpoints

-   **Elasticsearch**: `http://localhost:9200`
-   **Kibana**: `http://localhost:5601`
-   **APM Server**: `http://localhost:8200`

## Stopping the Environment

To stop and remove all the containers, networks, and volumes created by Docker Compose, run:

```bash
docker-compose down
```

If you want to stop the services without removing them, you can use `docker-compose stop`.

## Configuration Overview

The `docker-compose.yml` file defines the three core services of the monitoring stack:

-   **`elasticsearch`**: The database where all APM data, logs, and metrics are stored.
    -   `xpack.security.enabled=false` is set for ease of use in local development, disabling authentication.
-   **`kibana`**: The web interface for visualizing data stored in Elasticsearch. It's configured to connect to the `elasticsearch` service.
-   **`apm-server`**: Receives data from the APM agents (like the Python agent in your Django app). It's configured to forward this data to `elasticsearch` and to link with `kibana` for setup purposes.
    -   `apm-server.rum.enabled=true` is enabled to allow for Real User Monitoring (RUM) from front-end applications if needed.