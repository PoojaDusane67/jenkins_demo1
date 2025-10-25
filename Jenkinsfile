pipeline {
    agent any
    stages {
        stage ("checkout code") {
            steps{
                checkout scm
            }
        }

        stage ("Run extract.py") {
            steps {
                bat "C:\\Users\\Hp\\AppData\\Local\\Programs\\Python\\Python313\\python.exe extract.py"
            }
        }
        
    }
}