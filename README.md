# 🐙 GitHub Cloud Connector — Backend

> A lightweight backend connector that integrates with the **GitHub REST API** to authenticate, fetch repositories, and manage issues — built with clean, modular code.

---

## 📌 About the Project

This project is a **GitHub Cloud Connector** that demonstrates the ability to:

- Authenticate securely with GitHub using a Personal Access Token (PAT)
- Integrate with the GitHub REST API
- Expose clean, usable REST API endpoints
- Handle errors gracefully for invalid inputs and API failures

---

## ✨ Features

- 🔐 **Secure Authentication** — PAT-based auth via environment variables (no hardcoding)
- 📂 **Fetch Repositories** — List all public/private repos for any GitHub user or org
- 🐛 **Create Issues** — Create a new issue in any repository
- 📋 **List Issues** — Retrieve all open issues from a repository
- ⚙️ **Modular Code Structure** — Clean separation of routes, services, and config
- 🛡️ **Error Handling** — Proper responses for API failures and invalid inputs

---

## 🛠️ Tech Stack

| Layer        | Technology              |
|--------------|-------------------------|
| Language     | Python / .NET (C#)      |
| Framework    | FastAPI / ASP.NET Core  |
| Auth         | GitHub Personal Access Token (PAT) |
| API          | GitHub REST API v3      |
| HTTP Client  | httpx / HttpClient      |
| Config       | .env / appsettings.json |

---

## 📁 Project Structure

```
github-connector-backend/
├── app/                        # (Python / FastAPI)
│   ├── main.py                 # App entry point
│   ├── config.py               # Environment config
│   ├── routes/
│   │   ├── repos.py            # /repos endpoint
│   │   └── issues.py           # /create-issue, /list-issues endpoints
│   └── services/
│       └── github_service.py   # GitHub API integration logic
├── .env.example                # Environment variable template
├── .gitignore
├── requirements.txt            # Python dependencies
└── README.md
```

> For **.NET / ASP.NET Core**, the structure follows Controllers → Services → Models pattern.

---

## 🚀 Getting Started

### ✅ Prerequisites

- Python **3.10+** (or .NET **7+**)
- pip / dotnet CLI
- A **GitHub Personal Access Token**

---

### 🔐 Generate a GitHub PAT

1. Go to → [GitHub Settings → Developer Settings → Personal Access Tokens](https://github.com/settings/tokens)
2. Click **"Generate new token (classic)"**
3. Select scopes: `repo`, `read:org`, `issues`
4. Copy the generated token

---

### 📦 Installation

#### Python / FastAPI

```bash
# 1. Clone the repository
git clone https://github.com/Saraswatikumar001/git-backend
cd github-connector-backend

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```
---
### 🔧 Environment Setup

Create your `.env` file from the example:

```bash
cp .env.example .env
```

Add your GitHub token inside `.env`:

```env
GITHUB_TOKEN=your_personal_access_token_here
GITHUB_API_URL=https://api.github.com
```

> ⚠️ Never commit your `.env` file. It is already listed in `.gitignore`.

---

### ▶️ Run the App

#### Python / FastAPI

```bash
uvicorn app.main:app --reload
```

Server starts at → **http://localhost:8000**

Interactive API docs → **http://localhost:8000/docs**
---
## 🔌 API Endpoints

### Base URL
```
http://localhost:8000
```

---

### 1. Fetch Repositories

```http
GET /repos?username={github_username}
```

**Query Params:**

| Param      | Type   | Required | Description              |
|------------|--------|----------|--------------------------|
| `username` | string | ✅ Yes   | GitHub username or org   |

**Example Request:**
```bash
curl http://localhost:8000/repos?username=octocat
```

**Example Response:**
```json
[
  {
    "id": 123456,
    "name": "Hello-World",
    "full_name": "octocat/Hello-World",
    "private": false,
    "html_url": "https://github.com/octocat/Hello-World"
  }
]
```

---

### 2. Create an Issue

```http
POST /create-issue
```

**Request Body (JSON):**

| Field        | Type   | Required | Description              |
|--------------|--------|----------|--------------------------|
| `owner`      | string | ✅ Yes   | Repository owner         |
| `repo`       | string | ✅ Yes   | Repository name          |
| `title`      | string | ✅ Yes   | Issue title              |
| `body`       | string | ❌ No    | Issue description        |

**Example Request:**
```bash
curl -X POST http://localhost:8000/create-issue \
  -H "Content-Type: application/json" \
  -d '{
    "owner": "octocat",
    "repo": "Hello-World",
    "title": "Found a bug",
    "body": "Something is not working correctly."
  }'
```

**Example Response:**
```json
{
  "id": 987654,
  "number": 42,
  "title": "Found a bug",
  "html_url": "https://github.com/octocat/Hello-World/issues/42",
  "state": "open"
}
```

---

### 3. List Issues

```http
GET /list-issues?owner={owner}&repo={repo}
```

**Query Params:**

| Param   | Type   | Required | Description          |
|---------|--------|----------|----------------------|
| `owner` | string | ✅ Yes   | Repository owner     |
| `repo`  | string | ✅ Yes   | Repository name      |

**Example Request:**
```bash
curl http://localhost:8000/list-issues?owner=octocat&repo=Hello-World
```

**Example Response:**
```json
[
  {
    "number": 42,
    "title": "Found a bug",
    "state": "open",
    "html_url": "https://github.com/octocat/Hello-World/issues/42"
  }
]
```

---

## 🛡️ Error Handling

The API returns standard HTTP status codes with descriptive messages:

| Status Code | Meaning                            |
|-------------|------------------------------------|
| `200`       | Success                            |
| `400`       | Bad Request — missing/invalid input|
| `401`       | Unauthorized — invalid/missing PAT |
| `404`       | Not Found — user or repo not found |
| `422`       | Unprocessable Entity               |
| `500`       | Internal Server Error              |

---

## 📋 Deliverables Checklist

- [x] Source code (this repository)
- [x] Secure PAT-based authentication
- [x] `/repos` — Fetch repositories
- [x] `/create-issue` — Create an issue
- [x] `/list-issues` — List issues
- [x] Error handling for API failures & invalid inputs
- [x] README with setup + API docs


---

## 📄 License

This project is licensed under the [MIT License](./LICENSE).

---

<p align="center">Made with ❤️ using GitHub REST API</p>