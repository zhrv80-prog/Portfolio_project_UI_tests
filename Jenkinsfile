pipeline {
    agent {
        docker { image 'mcr.microsoft.com/playwright/python:v1.62.0-jammy' }
    }
    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/zhrv80-prog/Portfolio_project_UI_tests.git'
            }
        }
        stage('Install Dependencies') {
            steps {
                sh '''
                  python -m pip install --upgrade pip
                  pip install -r requirements.txt
                '''
            }
        }
        stage('Run Tests') {
            steps {
                withCredentials([
                    string(credentialsId: 'LOGIN',    variable: 'LOGIN'),
                    string(credentialsId: 'PASSWORD', variable: 'PASSWORD')
                ]) {
                    sh '''
                      mkdir -p results allure-results
                      pytest tests/ --junitxml=results/test-results.xml --alluredir=allure-results
                    '''
                }
            }
            post {
                always {
                    script {
                        try {
                            stash includes: 'results/test-results.xml', name: 'test-results'
                        } catch (Exception e) {
                            echo "Не удалось застэшить test-results: ${e.message}"
                        }
                        try {
                            stash includes: 'allure-results/**', name: 'allure-results'
                        } catch (Exception e) {
                            echo "Не удалось застэшить allure-results: ${e.message}"
                        }
                    }
                }
            }
        }
    }
    post {
        always {
            script {
                try {
                    unstash 'test-results'
                    junit 'results/test-results.xml'
                } catch (Exception e) {
                    echo "JUnit-отчёт недоступен: ${e.message}"
                }
                try {
                    unstash 'allure-results'
                    archiveArtifacts artifacts: 'allure-results/**', allowEmptyArchive: true
                } catch (Exception e) {
                    echo "Allure-отчёт недоступен: ${e.message}"
                }
            }
        }
    }
}