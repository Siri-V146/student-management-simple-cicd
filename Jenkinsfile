
pipeline {
    agent any

    options {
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
            steps {
                bat '''
                    docker rm -f %CONTAINER_NAME% >NUL 2>&1
                    docker run -d --restart unless-stopped --name %CONTAINER_NAME% -p %APP_PORT%:80 %APP_IMAGE%
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Deployment Health Check') {
            steps {
                bat '''
                    powershell -NoProfile -ExecutionPolicy Bypass -Command "$ok=$false; for($i=0; $i -lt 15; $i++){ try { $r=Invoke-WebRequest -Uri 'http://localhost:%APP_PORT%/' -UseBasicParsing -TimeoutSec 3; if($r.StatusCode -eq 200){$ok=$true; break} } catch {}; Start-Sleep -Seconds 2 }; if(-not $ok){ Write-Error 'Application health check failed'; exit 1 }; Write-Output 'Application is available at http://localhost:%APP_PORT%/'"
                '''
            }
        }

        stage('Start Continuous Monitoring') {
            steps {
                bat '''
                    powershell -NoProfile -ExecutionPolicy Bypass -Command "$logDir = Join-Path $env:WORKSPACE 'logs'; New-Item -ItemType Directory -Force -Path $logDir | Out-Null; $pidFile = Join-Path $logDir 'monitor.pid'; if (Test-Path $pidFile) { $oldPid = Get-Content $pidFile; Stop-Process -Id $oldPid -Force -ErrorAction SilentlyContinue; Remove-Item $pidFile -Force }; $process = Start-Process -FilePath $env:PYTHON_EXE -ArgumentList 'monitor.py' -WorkingDirectory $env:WORKSPACE -WindowStyle Hidden -RedirectStandardOutput (Join-Path $logDir 'monitor-output.log') -RedirectStandardError (Join-Path $logDir 'monitor-error.log') -PassThru; $process.Id | Set-Content $pidFile; Start-Sleep -Seconds 2; if ($process.HasExited) { Write-Error 'Monitoring process failed to start'; exit 1 }; Write-Output ('Continuous monitoring started. Process ID: ' + $process.Id)"
                '''
            }
        }

    }

    post {
        success {
            echo 'SUCCESS: tests passed, Docker image built, container deployed, and health check passed.'
        }
        failure {
            echo 'FAILED: open the failed stage and Console Output to identify the error.'
        }
        always {
            echo 'Student Management CI/CD pipeline execution finished.'
        }
    }
}
