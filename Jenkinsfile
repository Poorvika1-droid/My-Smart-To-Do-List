
pipeline {
    agent any

    options {
        timestamps()
    }

    environment {
        IMAGE_NAME = 'flask-todo-app'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'py -3 -m pip install -r requirements.txt'
                bat 'py -3 -m pip install pytest flake8'
            }
        }

        stage('Code Quality') {
            steps {
                bat 'py -3 -m flake8 app.py test_app.py'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'py -3 -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t %IMAGE_NAME%:%BUILD_NUMBER% .'
            }
        }

        stage('Deploy Container') {
            steps {
                bat '''
                docker rm -f todo-container 2>NUL
                docker run -d --name todo-container -p 5000:5000 %IMAGE_NAME%:%BUILD_NUMBER%
                '''
            }
        }

        stage('Health Check') {
            steps {
                bat '''
                powershell -NoProfile -Command "$ok=$false; for($i=0;$i -lt 20;$i++){ try { Invoke-WebRequest 'http://localhost:5000' -UseBasicParsing -TimeoutSec 2 | Out-Null; $ok=$true; break } catch { Start-Sleep -Seconds 2 } }; if(-not $ok){ docker logs todo-container; exit 1 }"
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Flask To-Do application deployed!'
        }
        failure {
            echo 'FAILED: Check the Jenkins Console Output.'
        }
    }
}
