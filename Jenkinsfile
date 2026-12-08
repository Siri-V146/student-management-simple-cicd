pipeline {
    agent any

    options {
        // Use one explicit checkout stage in the Jenkins Stage View.
        skipDefaultCheckout(true)
    }

    environment {
        APP_IMAGE = 'student-management-simple:latest'
        CONTAINER_NAME = 'student-management-web'
        APP_PORT = '8081'
        PYTHON_EXE = 'C:\\Users\\Ganesha\\AppData\\Local\\Programs\\Python\\Python314\\python.exe'
    }

    stages {
        stage('Checkout Source Code') {
            steps {
                checkout scm
            }
        }

        stage('Validate and Test') {
            steps {
                bat '''
                    "%PYTHON_EXE%" --version
                    if errorlevel 1 exit /b 1

                    if not exist index.html exit /b 1
                    if not exist style.css exit /b 1
                    if not exist app.js exit /b 1

                    "%PYTHON_EXE%" -m unittest discover -s tests -p "test_*.py" -v
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t %APP_IMAGE% .'
            }
        }

        stage('Run Container') {
            when {
                branch 'main'
            }
            steps {
                bat '''
                    docker rm -f %CONTAINER_NAME% >NUL 2>&1
                    docker run -d --restart unless-stopped --name %CONTAINER_NAME% -p %APP_PORT%:80 %APP_IMAGE%
                '''
            }
        }

        stage('Deployment Health Check') {
            when {
                branch 'main'
            }
            steps {
                bat '''
                    powershell -NoProfile -ExecutionPolicy Bypass -Command "$ok=$false; for($i=0; $i -lt 15; $i++){ try { $r=Invoke-WebRequest -Uri 'http://localhost:%APP_PORT%/' -UseBasicParsing -TimeoutSec 3; if($r.StatusCode -eq 200){$ok=$true; break} } catch {}; Start-Sleep -Seconds 2 }; if(-not $ok){ Write-Error 'Application health check failed'; exit 1 }; Write-Output 'Application is available at http://localhost:%APP_PORT%/'"
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: tests passed, Docker image built, and application deployment verified.'
        }
        failure {
            echo 'FAILED: open the failed stage and Console Output to identify the error.'
        }
        always {
            echo 'Student Management CI/CD pipeline execution finished.'
        }
    }
}
