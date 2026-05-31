# PowerShell template for uploading paper6-github to GitHub.
# 1) Edit YOUR_USERNAME below.
# 2) Run this script from PowerShell inside D:\paper6-github.

$GitHubUser = "YOUR_USERNAME"
$RepoName = "paper6-sciviz-reticular-chemistry"
$RemoteUrl = "https://github.com/$GitHubUser/$RepoName.git"

git init
git branch -M main
git add .
git commit -m "Initial Digital Discovery reproducibility package"
git remote add origin $RemoteUrl
git push -u origin main
