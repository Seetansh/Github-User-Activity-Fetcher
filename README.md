# Github-User-Activity-Fetcher

A simple and efficient **command-line tool** to fetch and display a GitHub user's recent activity using the GitHub Events API.

This project helps you quickly view what a user has been doing on GitHub — such as commits, issues, stars, and more — directly from your terminal.

---

## 📌 Features

* 🔍 Fetch recent public activity of any GitHub user
* 📊 Displays activity in a clean, readable format
* ⚡ Lightweight (no external dependencies)
* 🛠 Handles errors like invalid usernames or network issues
* 💻 Easy to use CLI-based interface

---

## 🧠 How It Works

The script uses GitHub's public API:

```
https://api.github.com/users/{username}/events
```

It processes different event types such as:

* Push events (commits)
* Issues activity
* Repository stars
* Repository creation
* Other miscellaneous activities

---

## 🛠 Tech Stack

* **Python 3**
* Standard Libraries:

  * `urllib`
  * `json`
  * `sys`

---

## 📂 Project Structure

```
.
├── main.py   # Main script file
└── README.md # Project documentation
```

---

## ⚙️ Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/your-username/github-activity-cli.git
cd github-activity-cli
```

2. Ensure Python is installed:

```bash
python --version
```

---

## ▶️ Usage

Run the script with a GitHub username:

```bash
python main.py <github_username>
```

### Example:

```bash
python main.py torvalds
```

### Sample Output:

```
Output:
- Pushed 3 commit(s) to torvalds/linux
- Opened a new issue in torvalds/subsurface
- Starred torvalds/test-repo
- Created a new repository in torvalds/new-project
```

---

## ⚠️ Error Handling

The tool gracefully handles:

* ❌ Invalid usernames (404 error)
* 🌐 Network issues
* ⚡ Empty activity responses

---

## 📈 Future Improvements

* Add support for pagination (more activity results)
* Filter activity by type
* Add timestamps for each activity
* Convert into a web dashboard
* Add GitHub authentication for higher rate limits

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Submit a pull request

---

## 📜 License

This project is open-source and available under the **MIT License**.

---

## 💡 Inspiration

This project is inspired by the need for a quick and minimal way to monitor GitHub activity without opening the browser.

> Here is the link of the project challenge: https://roadmap.sh/projects/github-user-activity
