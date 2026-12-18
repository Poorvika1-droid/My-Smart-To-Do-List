pipeline {
    agent any

    environment {
        IMAGE_NAME = 'flask-todo-app'
        CONTAINER_NAME = "flask-todo-${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Code Quality') {
            steps {
                bat 'python -m flake8 app.py test_app.py'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'python -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t %IMAGE_NAME%:%BUILD_NUMBER% .'
            }
        }

        stage('Run Container') {
            steps {
                bat 'docker run --detach --name %CONTAINER_NAME% -p 5001:5000 %IMAGE_NAME%:%BUILD_NUMBER%'
            }
        }

        stage('Health Check') {
            steps {
                bat 'curl.exe --fail --retry 10 --retry-delay 1 --retry-connrefused http://127.0.0.1:5001/health'
            }
        }
    }

    post {
        always {
            script {
                bat(
                    script: 'docker rm --force %CONTAINER_NAME%',
                    returnStatus: true
                )
            }
        }

        success {
            script {
                if (env.SLACK_CHANNEL?.trim()) {
                    slackSend(
                        channel: env.SLACK_CHANNEL,
                        message: "SUCCESS: Flask To-Do pipeline completed. Build #${BUILD_NUMBER}",
                        color: 'good'
                    )
                } else {
                    echo 'Slack notification skipped: set SLACK_CHANNEL to enable it.'
                }
            }
        }

        failure {
            script {
                if (env.SLACK_CHANNEL?.trim()) {
                    slackSend(
                        channel: env.SLACK_CHANNEL,
                        message: "FAILURE: Flask To-Do pipeline failed. Build #${BUILD_NUMBER}",
                        color: 'danger'
                    )
                } else {
                    echo 'Slack notification skipped: set SLACK_CHANNEL to enable it.'
                }
            }
        }
    }
}
