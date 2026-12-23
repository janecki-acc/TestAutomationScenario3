pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
        disableConcurrentBuilds()
    }

    environment {
        PYTHON_EXE = 'C:\\Users\\mateusz.janecki\\AppData\\Local\\Programs\\Python\\Python314\\python.exe'
    }

    stages {
        stage('Checkout GitHub') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/janecki-acc/TestAutomationScenario3.git'
            }
        }

        stage('Create Virtual Environment') {
            steps {
                bat '"%PYTHON_EXE%" -m venv .venv'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Discover Tests') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pytest --collect-only -q'
            }
        }

        stage('Selenium Headless Smoke Test') {
            steps {
                bat '''
                    @echo off
                    .venv\\Scripts\\python.exe -c "from selenium import webdriver; o=webdriver.ChromeOptions(); o.add_argument('--headless=new'); d=webdriver.Chrome(options=o); d.get('https://example.com'); print('TITLE:', d.title); assert d.title == 'Example Domain'; d.quit()"
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Jenkins CI pipeline completed.'
        }

        failure {
            echo 'FAILURE: Check Console Output.'
        }
    }
}
