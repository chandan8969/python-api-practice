            # ***python_API_DevOps_Operations***
import requests
import os

from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json"
}
#url = "https://api.github.com/repos/chandan8969/python-api-practice"
base_url = "https://api.github.com"
user_name = "chandan8969"
Repo_name = "python-api-practice"
Repo_url = f"{base_url}/repos/{user_name}/{Repo_name}" # this will create the URL for the API request

def get_repo_data(Repo_url):
    response = requests.get(url = Repo_url, headers=HEADERS) # this will send a GET request to the specified URL and store the response
    print("status code:", response.status_code) # this will print the status code of the response
    data = response.json() # this will return the json response of the request
    print("Repository Name:", data["name"]) # this will print the name of the repository
    print("owner:", data["owner"]["login"]) # this will print the owner of the repository
    print("Visibility:", data["visibility"])
    print("Default Branch:",data["default_branch"])
    print("Open Issues:", data["open_issues_count"])
    print("Stars:", data["stargazers_count"])
    print("Forks:", data["forks_count"])
    
def get_repo_branches(Repo_url):
    branches_url = f"{Repo_url}/branches" # this will create the URL for the API request
    response = requests.get(url = branches_url) # this will send a GET request to the specified URL and store the response in the variable
    print("status code:", response.status_code) # this will print the status code of the response
    branches = response.json() # this will return the json response of the request  
    print("Branches of the repository:")
    for branch in branches: # this will iterate through the list of branches and print the name of each branch
        print(branch["name"])
         # this will print the name of the branch

def get_user(user_name = "chandan8969"):
    user_url = f"{base_url}/users/{user_name}" # this will create the URL for the API request
    response = requests.get(url = user_url, headers={"Accept": "application/json"}) # this will send a GET request to the specified URL and store the response in the variable
    print("status code:", response.status_code) # this will print the status code of the response
    data = response.json() # this will return the json response of the request
    print("User Name:", data["login"]) # this will print the name of the user
    print("Name:", data["name"]) # this will print the name of the user
    print("Company:", data["company"]) # this will print the company of the user
    print("Location:", data["location"]) # this will print the location of the user
    print("Public Repos:", data["public_repos"]) # this will print the number of public repositories of the user
    print("Followers:", data["followers"]) # this will print the number of followers of the user
    print("Following:", data["following"]) # this will print the number of following of the user

def get_commit_list(Repo_url):
   commits_url = f"{Repo_url}/commits" # this will create the URL for the API request
   response = requests.get(url = commits_url) # this will send a GET request to the specified URL and store the response in the variable
   print("status code:", response.status_code) # this will print the status code of the response
   commits = response.json() # this will return the json response of the request
   for commit in commits: # this will iterate through the list of commits and print the message of each commit
       print(commit["commit"]["message"]) # this will print the message of the commit
   print("Commits of the repository:")

def issue_list(Repo_url):
    issues_url = f"{Repo_url}/issues" # this will create the URL for the API request
    response = requests.get(url = issues_url) # this will send a GET request to the specified URL and store the response in the variable
    print("status code:", response.status_code) # this will print the status code of the response
    issues = response.json() # this will return the json response of the request
    for issue in issues: # this will iterate through the list of issues and print the title of each issue
        print(issue["number"], "-", issue["title"]) # this will print the number and title of the issue
    print("Issues of the repository:")

def create_issue(Repo_url, title, body):

    issues_url = f"{Repo_url}/issues"

    data = {
        "title": title,
        "body": body
    }

    response = requests.post(
        url=issues_url,
        headers=HEADERS,
        json=data
    )

    print("Status code:", response.status_code)

    issue = response.json()

    if response.status_code == 201:
        print(
            "Issue created:",
            issue["number"],
            "-",
            issue["title"]
        )
    else:
        print("Failed to create issue")
        print("Response:", issue)

def update_issue(Repo_url, issue_number, title=None, body=None, state=None):
    issues_url = f"{Repo_url}/issues/{issue_number}"

    data = {}
    if title:
        data["title"] = title
    if body:
        data["body"] = body
    if state:
        data["state"] = state

    response = requests.patch(
        url=issues_url,
        headers=HEADERS,
        json=data
    )

    print("Status code:", response.status_code)

    issue = response.json()

    if response.status_code == 200:
        print(
            "Issue updated:",
            issue["number"],
            "-",
            issue["title"]
        )
    else:
        print("Failed to update issue")
        print("Response:", issue)
update_issue(Repo_url, issue_number=1, title="Updated Issue Title", body="Updated issue body", state="open")

def add_comment_to_issue(Repo_url, issue_number, comment_body):
    comments_url = f"{Repo_url}/issues/{issue_number}/comments"

    data = {
        "body": comment_body
    }

    response = requests.post(
        url=comments_url,
        headers=HEADERS,
        json=data
    )

    print("Status code:", response.status_code)

    comment = response.json()

    if response.status_code == 201:
        print("Comment added to issue",issue_number,"-",comment["id"] )
    else:
        print("Failed to add comment")
        print("Response:", comment)
    

def close_issue(Repo_url, issue_number):
    issues_url = f"{Repo_url}/issues/{issue_number}"

    data = {
        "state": "closed"
    }

    response = requests.patch(
        url=issues_url,
        headers=HEADERS,
        json=data
    )

    print("Status code:", response.status_code)

    issue = response.json()

    if response.status_code == 200:
        print("Issue closed:", issue["number"], "-", issue["title"])
    else:
        print("Failed to close issue")
        print("Response:", issue)

def main():
    print("\n========== 1. Repository Details ==========")
    get_repo_data(Repo_url)
    print("\n========== 2. Repository Branches ==========")
    get_repo_branches(Repo_url)
    print("\n========== 3. User Details ==========")
    get_user(user_name)
    print("\n========== 4. Commit List ==========")
    get_commit_list(Repo_url)
    print("\n========== 5. Issue List ==========")
    issue_list(Repo_url)
    print("\n========== 6. Create Issue ==========")
    create_issue(Repo_url, title="New Issue", body="This is a new issue created via the API.")
    print("\n========== 7. Update Issue ==========")
    update_issue(Repo_url, issue_number=1, title="Updated Issue Title", body="Updated issue body", state="open")
    print("\n========== 8. Close Issue ==========")
    close_issue(Repo_url, issue_number=1)

if __name__ == "__main__":
    main()
