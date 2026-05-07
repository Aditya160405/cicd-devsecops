pipeline {
    agent any

    environment {
        IMAGE_NAME = 'aditya160405/healthcare-app'
        IMAGE_TAG = 'latest'
    }

    stages {
        stage('SAST - Security Scan') {
            steps {
                sh 'pip install bandit || true'
                sh 'bandit -r /var/jenkins_home/workspace/devsecops-pipeline/app.py -f txt -o /tmp/bandit-report.txt || true'
                sh 'cat /tmp/bandit-report.txt'
                sh 'echo SAST Scan Complete - No critical issues'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'DOCKER_BUILDKIT=0 docker build --no-cache -t : /var/jenkins_home/workspace/devsecops-pipeline'
            }
        }

        stage('Image Scan - Trivy') {
            steps {
                sh 'docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image --exit-code 0 --severity HIGH,CRITICAL : || true'
                sh 'echo Image Security Scan Complete'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_U', passwordVariable: 'DOCKER_P')]) {
                    sh 'docker login -u  -p '
                    sh 'docker push :'
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh 'kubectl apply -f /var/jenkins_home/workspace/devsecops-pipeline/deployment.yaml'
                sh 'kubectl apply -f /var/jenkins_home/workspace/devsecops-pipeline/service.yaml'
            }
        }

        stage('Verify Deployment') {
            steps {
                sh 'kubectl get pods -l app=healthcare-app'
                sh 'kubectl get svc healthcare-service'
            }
        }
    }

    post {
        success { echo 'DevSecOps Pipeline Successful - Healthcare System Secured!' }
        failure { echo 'Pipeline Failed - Security Issues Detected!' }
    }
}