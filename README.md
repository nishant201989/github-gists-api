 GitHub Gists API

## Overview

This project is a simple HTTP web server API built using Flask that interacts with the GitHub API to fetch publicly available gists for a given user.

---

##  Features

* Fetch public gists for a given GitHub user
* Clean JSON response format
* Error handling for common scenarios (404, rate limiting, etc.)
* Automated tests using pytest
* Dockerized for easy deployment

---

## ️ Tech Stack

* Python
* Flask
* Requests
* Pytest
* Docker

---

##  Project Structure

```
github-gists-api/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── services/
│   └── github_service.py
└── tests/
    └── test_app.py
```

---

## ️ Setup Instructions (Local)

### 1. Clone the repository

```
git clone <repository-url>
cd github-gists-api
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
python app.py
```

### 4. Access the API

Open in browser or Postman:

```
http://localhost:8080/<username>
```

Example:

```
http://localhost:8080/octocat
```

---

##  Run Tests

```
pytest -v
```
---

##  Run with Docker

### 1. Build the Docker image

```
docker build -t github-gists-api .
```

### . Run the container

```
docker run -p 8080:8080 github-gists-api
```

### 3. Access the API

```
http://localhost:8080/octocat
```

---

##  Error Handling

The API handles:

* `404` → User not found
* `403` → Rate limit exceeded
* `5xx` → GitHub API/server errors
* Network issues (timeouts, connection errors)

---

## Sample Response
 {
    "description": "Hello world!",
    "files": [
      "hello_world.rb"
    ],
    "id": "6cad326836d38bd3a7ae",
    "url": "https://gist.github.com/octocat/6cad326836d38bd3a7ae"
  },

---

## Notes

* Ensure Docker is installed before running containerized version
* The application listens on port **8080**

---
