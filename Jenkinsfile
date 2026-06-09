pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                sh 'docker build -t gova/flask-devops-project .'
            }
        }

        stage('Test') {
            steps {
                sh 'docker run --rm gova/flask-devops-project python -m unittest'
            }
        }

        stage('Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    sh 'echo $DOCKER_PASS | docker login -u $DOCKER_USER --password-stdin'
                    sh 'docker push gova/flask-devops-project'
                }
            }
        }
    }
}
