# GitHub Profile Tool

A Python CLI tool that fetches and displays a GitHub user's profile and repository stats using the GitHub API.

## What it does
- Fetches profile info (name, username, public repos, followers)
- Lists all repos and counts them by language

## Setup

1. Create a GitHub Personal Access Token with `read:user` scope at https://github.com/settings/tokens
2. Set it as an environment variable:

```
export GITHUB_TOKEN=your_token_here
```

## Usage

```
python3 github_profile.py
```

## Example output

```
Name: ismail
Username: Iszzmail
Public repos: 36
Followers: 0
Languages: {None: 10, 'JavaScript': 11, 'HTML': 6, 'Python': 1}
```

## Tech used
- Python 3
- requests library
- GitHub REST API
