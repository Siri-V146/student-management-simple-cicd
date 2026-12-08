# Student Management System – Simple CI/CD

A small frontend-only Student Management System used to demonstrate a basic CI/CD pipeline.

## Application
- Add student records
- Search by student ID, name, USN or department
- Delete student records
- Browser localStorage persistence

This is a classroom demo. Do not enter real or sensitive student information. localStorage is browser-local, not a shared database.

## Requirements
- Git
- Python 3
- Jenkins (running on Windows for the supplied Jenkinsfile)
- Docker Desktop

## Run locally
From this folder:

```powershell
py -3 -m http.server 8000
```

Open http://localhost:8000.

## Run tests locally
```powershell
py -3 -m unittest discover -s tests -p "test_*.py" -v
```

Expected: 3 tests pass.

## Build and run with Docker manually
```powershell
docker build -t student-management-simple:latest .
docker rm -f student-management-web
docker run -d --name student-management-web -p 8081:80 student-management-simple:latest
```

Open http://localhost:8081.

## Jenkins setup
1. Push this project to a GitHub repository.
2. In Jenkins, create a new Multibranch Pipeline.
3. Add the GitHub repository URL as the branch source.
4. Set the script path to `Jenkinsfile`.
5. Scan the repository and build the `main` branch.

The pipeline has five visible stages: Checkout Source Code, Validate and Test, Build Docker Image, Run Container, and Deployment Health Check. The explicit checkout stage is used with `skipDefaultCheckout(true)` to avoid a duplicate automatic checkout stage. Deployment and health check run on the `main` branch.

## Important Windows setup
The supplied Jenkinsfile uses the Python 3.14 executable path:
`C:\Users\Ganesha\AppData\Local\Programs\Python\Python314\python.exe`

If Python is installed elsewhere, update `PYTHON_EXE` in the Jenkinsfile to the actual `python.exe` path visible to the Jenkins service.

Docker Desktop must be running, and the Jenkins service account must be able to run Docker commands.

Jenkins itself uses port 8080 in this setup, so the application uses port 8081.

## Pipeline tools
- Git/GitHub: version control
- Jenkins: pipeline automation
- Python unittest: automated tests
- Docker: image build and container deployment
- Nginx: serves the static website
