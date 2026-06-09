pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                sh 'docker build -t gova20/flask-devops-project:latest .'
            }
        }

        stage('Test') {
            steps {
                sh 'docker run --rm gova20/flask-devops-project:latest python -m unittest'
            }
        }

        stage('Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    sh 'echo $DOCKER_PASS | docker login -u $DOCKER_USER --password-stdin'
                    sh 'docker push gova20/flask-devops-project:latest'
                }
            }
        }
    }
}
