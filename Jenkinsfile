pipeline{
  agent any
  stagea{
    stage('checout'){
      steps{
        checkout scm
      }
    }
    stage('build'){
      steps{
        echo "verifying python application"
        bat '"C:\\Users\\manasvi\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m py_compile app.py'
      }
    }
    stage('test'){
      steps{
        echo "excuting automated tests"
        bat '"C:\\Users\\manasvi\\AppData\\Local\\Programs\\Python\\Python313\\python.exe"  -m unittest app'
      }
    }
    stage('run'){
      steps{
        bat '"C:\\Users\\manasvi\\AppData\\Local\\Programs\\Python\\Python313\\python.exe"  app.py'
      }
    }
  }
  post{
    success{
      echo "ci pipeline success"
    }
    failure{
      echo "ci pipleine failed"
    }
  }
}
