**Project: Online Banking Application**
====================================
The project has one main branch: main

Three developers are assigned different features:

|Developer | Feature |
| ------------ | ------------ |
|John|Login Module|
| Sarah  |Fund Transfer Module   |
| Mike  |Account Statement Module   |

Initial Repository Structure:
------------------------------
GitHub Repository

banking-app
- main
- login.py
- account.py
- README.md


**Create Empty Repository in GitHub: banking-app**
Don't create README
Don't create .gitignore
Don't create License

Git-Bash local project folder
GitHub will show instructions like:
git remote add origin https://github.com/karvjnz/banking-app.git
git branch -M main
git push -u origin main

Run exactly those commands.
No merge conflicts.
No unrelated histories.

change local repo name to "main" from "master" if it is displated as "Master"
git branch -M main

so your local branch name matches GitHub's default branch name. This avoids confusion later when practicing pull, merge, and pull requests.

**GitHub Repository (banking-app)**
-------------------------------------------
main
- account.py
- login.py
- README.md (if present)

And locally: D:\Git-Bank\banking-app
- main
- account.py
- login.py
- .git

You are now at the same starting point as a real developer joining a project.

**Next: Simulate a Real Development Workflow: Developer 1**
Check Current Branch

git branch
Output: * main

**Create a Feature Branch:**

Imagine you are assigned a new feature:
"Add a welcome message after successful login."

**Create a branch:**
git checkout -b feature/login-enhancement
git branch

Output:
* feature/login-enhancement
  main

The new branch starts as a copy of main.
main
  │
  └── feature/login-enhancement


**Modify login.py**
Change:
print("Login Successful")
to:
print(f"Welcome {username}")
print("Login Successful")

**Check Changes:**
git status
Output: modified: login.py

**See the exact change:**
git diff
This is one of the most useful commands in Git.

**Commit the Change:**
git add .
git commit -m "Added welcome message after successful login"

**View history:**
git log --oneline

**Push Feature Branch:**
git push -u origin feature/login-enhancement

**Now GitHub contains:**
main
feature/login-enhancement
Refresh GitHub and you'll see the new branch.

**Create a Pull Request**
On GitHub you'll see: Compare & pull request
Click it.

GitHub compares:
feature/login-enhancement --> main

You'll see:
+ print(f"Welcome {username}")
Create the PR.

**Merge Pull Request**
After review: Merge Pull Request

**GitHub merges:**
feature/login-enhancement --> main
Now GitHub's main branch contains the new code.

Update Your Local Main Branch: Your local main still has the old code.

**Switch:**
git checkout main

**Pull latest:**
git pull origin main
Now your local main receives the merged code from GitHub.

**Real Team Workflow:**
-----------------------------

When you eventually simulate 3 developers, you'll repeatedly use:

git checkout main
git pull origin main
git checkout -b feature/new-feature


After Work...
git add .
git commit -m "message"
git push origin feature/new-feature

Then:
GitHub PR --> Code Review --> Merge --> main

Useful Commands to Practice:
---------------------------------
git branch
git status
git log --oneline
git diff
git checkout main
git checkout feature/login-enhancement
git pull origin main
git push

