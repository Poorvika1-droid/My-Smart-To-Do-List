# Flask To-Do App

## Run with Docker

From the project directory:

```powershell
docker build -t flask-todo-app .
docker run --rm -p 5000:5000 flask-todo-app
```

Open <http://localhost:5000>. To stop the container, press `Ctrl+C`.

## GitHub Actions

The workflow in `.github/workflows/ci.yml` runs on every push and pull request. It installs dependencies, runs Flake8 and pytest, then builds the Docker image. No registry credentials are needed because the image is built for verification, not pushed.

## Jenkins and Slack

1. Create a Jenkins Pipeline or Multibranch Pipeline job pointing at this GitHub repository. The `Jenkinsfile` checks out the job's configured repository; it does not contain a hard-coded repository URL.
2. Ensure the Jenkins agent has Python, Docker, and `curl.exe` installed and can access the Docker daemon. Install the Jenkins Slack Notification plugin and configure its Slack workspace integration in Jenkins.
3. Configure the job or folder environment variable `SLACK_CHANNEL` with the destination channel (for example, `#builds`). Slack notifications are skipped when it is unset.
4. To trigger Jenkins on GitHub pushes, configure a GitHub webhook for the Jenkins endpoint and enable the appropriate GitHub webhook trigger on the job.

Jenkins installs project dependencies, runs lint and tests, builds the Docker image, starts it on host port 5001, checks `/health`, and removes the test container afterward. Using a different host port avoids colliding with the local Flask app on port 5000. Jenkins agents running Windows are supported by this Jenkinsfile.
