pipeline {
    agent {
        label 'selenium-windows'
    }

    options {
        skipDefaultCheckout(true)
        timestamps()
        disableConcurrentBuilds()
    }

    triggers {
        pollSCM('H/5 * * * *')
    }

    parameters {
        booleanParam(
            name: 'RUN_SALESFORCE_LOGIN_DIAGNOSTICS',
            defaultValue: false,
            description: 'Run Salesforce login diagnostics manually'
        )

        booleanParam(
            name: 'RUN_SALESFORCE_E2E',
            defaultValue: false,
            description: 'Run full Salesforce E2E manually'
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

        stage('Clean Test Reports') {
            steps {
                bat '''
                    @echo off
                    if exist reports rmdir /s /q reports
                    mkdir reports
                '''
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

        stage('Chrome Tests') {
            steps {
                withEnv(['BROWSER=chrome', 'HEADLESS=true']) {
                    bat '''
                        @echo off
                        .venv\\Scripts\\python.exe -m pytest tests\\test_ci_smoke.py -v --junitxml=reports\\chrome.xml
                    '''
                }
            }
        }

        stage('Edge Tests') {
            steps {
                withEnv(['BROWSER=edge', 'HEADLESS=true']) {
                    bat '''
                        @echo off
                        .venv\\Scripts\\python.exe -m pytest tests\\test_ci_smoke.py -v --junitxml=reports\\edge.xml
                    '''
                }
            }
        }

        stage('Firefox Tests') {
            steps {
                withEnv(['BROWSER=firefox', 'HEADLESS=true']) {
                    bat '''
                        @echo off
                        .venv\\Scripts\\python.exe -m pytest tests\\test_ci_smoke.py -v --junitxml=reports\\firefox.xml
                    '''
                }
            }
        }

        stage('Salesforce Login Diagnostics') {
            when {
                expression {
                    return params.RUN_SALESFORCE_LOGIN_DIAGNOSTICS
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
                    withEnv(['BROWSER=chrome', 'HEADLESS=true']) {
                        bat '''
                            @echo off
                            .venv\\Scripts\\python.exe -m pytest tests\\test_salesforce_login_ci.py -v -s --tb=short --junitxml=reports\\salesforce-login.xml
                        '''
                    }
                }
            }
        }

        stage('Salesforce E2E Tests') {
            when {
                expression {
                    return params.RUN_SALESFORCE_E2E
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
                    withEnv(['BROWSER=chrome', 'HEADLESS=true']) {
                        bat '''
                            @echo off
                            .venv\\Scripts\\python.exe -m pytest tests\\test_e2e_salesforce.py -v -s --tb=short --junitxml=reports\\salesforce-e2e.xml
                        '''
                    }
                }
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