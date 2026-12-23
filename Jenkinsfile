pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
        disableConcurrentBuilds()
    }

    parameters {
        booleanParam(
            name: 'RUN_SALESFORCE_LOGIN_DIAGNOSTICS',
            defaultValue: false,
            description: 'Run Salesforce login diagnostics manually'
        )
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

        stage('Check Chrome') {
            steps {
                bat '''
                    @echo off
                    if exist "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" (
                        echo Chrome found
                    ) else (
                        echo Chrome not found
                        exit /b 1
                    )
                '''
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

        stage('Verify Salesforce Credentials') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'salesforce-test-credentials',
                        usernameVariable: 'SF_USERNAME',
                        passwordVariable: 'SF_PASSWORD'
                    )
                ]) {
                    bat '''
                        @echo off
                        .venv\\Scripts\\python.exe -c "import os; assert os.getenv('SF_USERNAME') and os.getenv('SF_PASSWORD'), 'Missing Salesforce credentials'; print('Salesforce credentials: CONFIGURED')"
                    '''
                }
            }
        }

        stage('Salesforce Login Diagnostics') {
            when {
                expression {
                    params.RUN_SALESFORCE_LOGIN_DIAGNOSTICS
                }
            }

            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'salesforce-test-credentials',
                        usernameVariable: 'SF_USERNAME',
                        passwordVariable: 'SF_PASSWORD'
                    )
                ]) {
                    withEnv(['HEADLESS=true']) {
                        bat '''
                            @echo off
                            .venv\\Scripts\\python.exe -m pytest tests\\test_salesforce_login_ci.py -v -s --tb=short --junitxml=reports\\salesforce-login.xml
                        '''
                    }
                }
            }
        }

        stage('Run pytest Smoke Tests') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pytest tests\\test_ci_smoke.py -v --junitxml=reports\\junit.xml'
            }
        }
    }

    post {
        always {
            junit testResults: 'reports/*.xml',
                  allowEmptyResults: true
        }

        success {
            echo 'SUCCESS: Jenkins CI pipeline completed.'
        }

        failure {
            echo 'FAILURE: Check Console Output.'
        }
    }
}