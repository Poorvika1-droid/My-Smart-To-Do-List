
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'flask-todo-app'
        CONTAINER_NAME = 'todo-container'
        PYTHON = 'C:\\Users\\poorv\\AppData\\Local\\Programs\\Python\\Python312\\python.exe'
        DOCKER = 'C:\\Users\\poorv\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
                bat '"%PYTHON%" -m pip install pytest flake8'
            }
        }

        stage('Code Quality') {
            steps {
                bat '"%PYTHON%" -m flake8 app.py test_app.py'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"%PYTHON%" -m pytest -v'
            }
        }

        stage('Check Docker') {
            steps {
                bat '"%DOCKER%" version'
                bat '"%DOCKER%" info'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"%DOCKER%" build -t %IMAGE_NAME%:%BUILD_NUMBER% .'
            }
        }

        stage('Deploy Container') {
            steps {
                bat '''
                    "%DOCKER%" rm -f %CONTAINER_NAME% 2>NUL
                    "%DOCKER%" run -d --name %CONTAINER_NAME% -p 5000:5000 %IMAGE_NAME%:%BUILD_NUMBER%
                '''
            }
        }

        stage('Health Check') {
            steps {
                bat '''
                    "%PYTHON%" -c "import time, urllib.request, sys; url='http://localhost:5000'; success=False; exec('for i in range(20):\\n try:\\n  urllib.request.urlopen(url, timeout=2)\\n  success=True\\n  break\\n except Exception:\\n  time.sleep(2)'); print('Application is running!' if success else 'Application health check failed'); sys.exit(0 if success else 1)"
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Flask To-Do application deployed successfully!'
            echo 'Open http://localhost:5000 to access the application.'
        }

        failure {
            echo 'FAILED: Check Jenkins Console Output for the error.'
        }
    }
}
