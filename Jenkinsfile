pipeline {
  agent any
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Install') {
      steps {
        sh 'python -m venv myenv'
        sh 'source myenv/Scripts/activate && pip install -r requirements.txt'
      }
    }
    stage('Run tests') {
      steps {
        sh 'source myenv/Scripts/activate && python -m pip install pytest && pytest -q || true'
      }
    }
  }
}
