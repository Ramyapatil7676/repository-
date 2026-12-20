
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Python source code downloaded from GitHub'
            }
        }

        stage('Build') {
            steps {
                echo 'Checking Python application'

                bat 'python -m py_compile calculator.py'

                bat 'python -m py_compile test_calculator.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Running automated Python tests'

                bat 'python -m unittest -v test_calculator'
            }
        }

        stage('Execute') {
            steps {
                echo 'Executing Python Calculator'

                bat 'python calculator.py'
            }
        }
    }

    post {
        success {
            echo 'Python CI Pipeline completed successfully!'
        }

        failure {
            echo 'Python CI Pipeline failed!'
        }
    }
}
