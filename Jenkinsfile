pipeline {
    agent {
        label 'selenium-windows'
    }

    options {
        skipDefaultCheckout(true)
        timestamps()
        disableConcurrentBuilds()
    }

    parameters {
        choice(
            name: 'BROWSER',
            choices: ['chrome', 'edge', 'firefox'],
            description: 'Select browser for Selenium tests'
        )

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

        stage('Check Browser Environment') {
            steps {
                echo "Selected browser: ${params.BROWSER}"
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
                    withEnv([
                        "BROWSER=${params.BROWSER}",
                        'HEADLESS=true'
                    ]) {
                        bat '''
                            @echo off
                            .venv\\Scripts\\python.exe -m pytest tests\\test_salesforce_login_ci.py -v -s --tb=short --junitxml=reports\\salesforce-login.xml
                        '''
                    }
                }
            }
        }

        stage('Edge Headless Diagnostics') {
            when {
                expression {
                    return params.BROWSER == 'edge'
                }
            }

            steps {
                bat '''
                    @echo off
                    .venv\\Scripts\\python.exe -c "from selenium import webdriver; o=webdriver.EdgeOptions(); o.add_argument('--headless=new'); d=webdriver.Edge(options=o); d.get('https://example.com'); print('BROWSER:', d.capabilities['browserName']); print('TITLE:', d.title); d.quit()"
                '''
            }
        }

        stage('Run pytest Smoke Tests') {
            steps {
                withEnv([
                    "BROWSER=${params.BROWSER}",
                    'HEADLESS=true'
                ]) {
                    bat '''
                        @echo off
                        .venv\\Scripts\\python.exe -m pytest tests\\test_ci_smoke.py -v -s --junitxml=reports\\junit.xml
                    '''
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