pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    environment {
        APP_PORT = '5001'
        APP_DIR = '/var/lib/jenkins/hello-app'
        DATA_DIR = '/var/lib/jenkins/hello-app/data'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv .venv

                    .venv/bin/python -m pip install \
                        -r requirements.txt pytest
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    .venv/bin/python -m pytest \
                        test_app.py -v
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    mkdir -p "$APP_DIR"
                    mkdir -p "$DATA_DIR"

                    if [ -f "$APP_DIR/app.pid" ]; then
                        OLD_PID=$(cat "$APP_DIR/app.pid")

                        if kill -0 "$OLD_PID" 2>/dev/null; then
                            kill "$OLD_PID"

                            for i in $(seq 1 10); do
                                if ! kill -0 "$OLD_PID" 2>/dev/null; then
                                    break
                                fi
                                sleep 1
                            done
                        fi

                        rm -f "$APP_DIR/app.pid"
                    fi

                    cp app.py requirements.txt "$APP_DIR/"

                    python3 -m venv "$APP_DIR/.venv"

                    "$APP_DIR/.venv/bin/python" -m pip install \
                        -r "$APP_DIR/requirements.txt"

                    cd "$APP_DIR"

                    export JENKINS_NODE_COOKIE=dontKillMe
                    export DATA_DIR

                    nohup "$APP_DIR/.venv/bin/flask" --app app run \
                        --host=0.0.0.0 \
                        --port="$APP_PORT" \
                        > "$APP_DIR/app.log" 2>&1 < /dev/null &

                    echo $! > "$APP_DIR/app.pid"
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    curl --fail --show-error \
                        --retry 10 \
                        --retry-connrefused \
                        --retry-delay 2 \
                        http://localhost:$APP_PORT/

                    echo

                    echo "$BUILD_NUMBER" > version.txt
                    cat version.txt
                '''

                archiveArtifacts(
                    artifacts: 'app.py,requirements.txt,test_app.py,Jenkinsfile,version.txt',
                    fingerprint: true
                )
            }
        }
    }

    post {
        success {
            echo 'Application deployed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}
